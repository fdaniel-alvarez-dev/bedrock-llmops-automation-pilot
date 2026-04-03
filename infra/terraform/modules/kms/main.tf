terraform {
  required_providers {
    aws = {
      source = "hashicorp/aws"
    }
  }
}

resource "aws_kms_key" "this" {
  description             = "${var.name_prefix} key"
  deletion_window_in_days = 7
  enable_key_rotation     = true
  tags                    = var.tags
}

