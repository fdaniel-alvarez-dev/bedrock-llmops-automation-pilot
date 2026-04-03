terraform {
  required_providers {
    aws = {
      source = "hashicorp/aws"
    }
  }
}

# Scaffold only: full routes/integrations should be wired once Lambda packaging is stable.
resource "aws_apigatewayv2_api" "this" {
  name          = "${var.name_prefix}-api"
  protocol_type = "HTTP"
  tags          = var.tags
}

resource "aws_apigatewayv2_stage" "default" {
  api_id      = aws_apigatewayv2_api.this.id
  name        = "$default"
  auto_deploy = true

  default_route_settings {
    throttling_burst_limit = var.throttling_burst_limit
    throttling_rate_limit  = var.throttling_rate_limit
  }

  dynamic "access_log_settings" {
    for_each = var.access_log_destination_arn == null ? [] : [1]
    content {
      destination_arn = var.access_log_destination_arn
      format = jsonencode({
        requestId  = "$context.requestId"
        ip         = "$context.identity.sourceIp"
        requestTime = "$context.requestTime"
        httpMethod = "$context.httpMethod"
        path       = "$context.path"
        status     = "$context.status"
        responseLength = "$context.responseLength"
      })
    }
  }

  tags = var.tags
}
