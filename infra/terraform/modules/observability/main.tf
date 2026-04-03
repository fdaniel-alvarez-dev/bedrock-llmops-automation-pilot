terraform {
  required_providers {
    aws = {
      source = "hashicorp/aws"
    }
  }
}

resource "aws_cloudwatch_log_group" "app" {
  name              = "/aws/lambda/${var.name_prefix}"
  retention_in_days = var.log_retention_days
  tags              = var.tags
}

resource "aws_cloudwatch_log_group" "apigw_access" {
  name              = "/aws/apigw/${var.name_prefix}"
  retention_in_days = var.log_retention_days
  tags              = var.tags
}
