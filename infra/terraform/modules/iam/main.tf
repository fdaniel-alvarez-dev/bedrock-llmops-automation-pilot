terraform {
  required_providers {
    aws = {
      source = "hashicorp/aws"
    }
  }
}

# Scaffold only: least-privilege policies should be added per component.
resource "aws_iam_role" "lambda_role" {
  name = "${var.name_prefix}-lambda-role"
  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Effect = "Allow"
        Principal = { Service = "lambda.amazonaws.com" }
        Action = "sts:AssumeRole"
      }
    ]
  })
  tags = var.tags
}

resource "aws_iam_role_policy_attachment" "basic_logs" {
  role       = aws_iam_role.lambda_role.name
  policy_arn = "arn:aws:iam::aws:policy/service-role/AWSLambdaBasicExecutionRole"
}

resource "aws_iam_role_policy_attachment" "xray" {
  role       = aws_iam_role.lambda_role.name
  policy_arn = "arn:aws:iam::aws:policy/AWSXRayDaemonWriteAccess"
}

data "aws_iam_policy_document" "bedrock_invoke" {
  count = var.embed_model_id == null || var.generation_model_id == null ? 0 : 1
  statement {
    sid     = "BedrockInvokeModels"
    effect  = "Allow"
    actions = ["bedrock:InvokeModel", "bedrock:InvokeModelWithResponseStream"]
    resources = [
      "arn:aws:bedrock:${var.aws_region}::foundation-model/${var.embed_model_id}",
      "arn:aws:bedrock:${var.aws_region}::foundation-model/${var.generation_model_id}",
    ]
  }
}

resource "aws_iam_policy" "bedrock_invoke" {
  count  = length(data.aws_iam_policy_document.bedrock_invoke) == 0 ? 0 : 1
  name   = "${var.name_prefix}-bedrock-invoke"
  policy = data.aws_iam_policy_document.bedrock_invoke[0].json
  tags   = var.tags
}

resource "aws_iam_role_policy_attachment" "bedrock_invoke" {
  count      = length(aws_iam_policy.bedrock_invoke) == 0 ? 0 : 1
  role       = aws_iam_role.lambda_role.name
  policy_arn = aws_iam_policy.bedrock_invoke[0].arn
}

data "aws_iam_policy_document" "s3_read_docs" {
  count = var.documents_bucket_arn == null ? 0 : 1
  statement {
    sid     = "ReadDocuments"
    effect  = "Allow"
    actions = ["s3:GetObject", "s3:ListBucket"]
    resources = [
      var.documents_bucket_arn,
      "${var.documents_bucket_arn}/*",
    ]
  }
}

resource "aws_iam_policy" "s3_read_docs" {
  count  = length(data.aws_iam_policy_document.s3_read_docs) == 0 ? 0 : 1
  name   = "${var.name_prefix}-s3-read-docs"
  policy = data.aws_iam_policy_document.s3_read_docs[0].json
  tags   = var.tags
}

resource "aws_iam_role_policy_attachment" "s3_read_docs" {
  count      = length(aws_iam_policy.s3_read_docs) == 0 ? 0 : 1
  role       = aws_iam_role.lambda_role.name
  policy_arn = aws_iam_policy.s3_read_docs[0].arn
}
