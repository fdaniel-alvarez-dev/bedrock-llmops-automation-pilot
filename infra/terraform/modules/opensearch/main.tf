terraform {
  required_providers {
    aws = {
      source = "hashicorp/aws"
    }
  }
}

# Scaffold only: OpenSearch Serverless wiring is environment-specific and needs security policies.
resource "aws_opensearchserverless_collection" "this" {
  name = "${var.name_prefix}-aoss"
  type = "VECTORSEARCH"
  tags = var.tags
}

