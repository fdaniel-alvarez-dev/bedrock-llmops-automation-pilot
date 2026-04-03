variable "project_name" {
  type = string
}

variable "environment" {
  type = string
}

variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "tags" {
  type    = map(string)
  default = {}
}

variable "tag_owner" {
  type = string
}

variable "tag_system" {
  type    = string
  default = "bedrock-rag"
}

variable "tag_cost_center" {
  type    = string
  default = "unknown"
}

variable "tag_business_unit" {
  type    = string
  default = "platform"
}

variable "source_documents_bucket" {
  type = string
}

variable "embedding_model_id" {
  type = string
}

variable "generation_model_id" {
  type = string
}

variable "vector_index_name" {
  type = string
}

variable "lambda_memory_mb" {
  type    = number
  default = 512
}

variable "lambda_timeout_seconds" {
  type    = number
  default = 30
}

variable "log_retention_days" {
  type    = number
  default = 14
}

variable "apigw_throttling_rate_limit" {
  type    = number
  default = 10
}

variable "apigw_throttling_burst_limit" {
  type    = number
  default = 20
}

variable "lambda_reserved_concurrency" {
  type    = number
  default = -1
}

variable "max_top_k" {
  type    = number
  default = 10
}

variable "max_question_chars" {
  type    = number
  default = 2000
}

variable "max_doc_chars" {
  type    = number
  default = 200000
}
