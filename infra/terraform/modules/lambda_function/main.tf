terraform {
  required_providers {
    aws = {
      source = "hashicorp/aws"
    }
  }
}

# Scaffold only: packaging and code deploy handled by CI/CD or separate pipeline.
resource "aws_lambda_function" "this" {
  function_name = "${var.name_prefix}-placeholder"
  role          = var.role_arn
  handler       = "handler.handler"
  runtime       = "python3.12"

  filename         = var.package_path
  source_code_hash = filebase64sha256(var.package_path)

  memory_size = var.memory_size
  timeout     = var.timeout_seconds
  reserved_concurrent_executions = var.reserved_concurrent_executions

  tracing_config {
    mode = "Active"
  }

  environment {
    variables = var.environment_variables
  }

  tags = var.tags
}
