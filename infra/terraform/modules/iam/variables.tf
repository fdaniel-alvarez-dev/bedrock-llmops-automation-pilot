variable "name_prefix" {
  type = string
}

variable "aws_region" {
  type    = string
  default = "us-east-1"
}

variable "documents_bucket_arn" {
  type    = string
  default = null
}

variable "embed_model_id" {
  type    = string
  default = null
}

variable "generation_model_id" {
  type    = string
  default = null
}

variable "tags" {
  type    = map(string)
  default = {}
}
