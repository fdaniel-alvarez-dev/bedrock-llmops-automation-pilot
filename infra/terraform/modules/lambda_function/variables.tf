variable "name_prefix" {
  type = string
}

variable "role_arn" {
  type    = string
  default = "arn:aws:iam::123456789012:role/placeholder"
}

variable "package_path" {
  type    = string
  default = "dist/lambda.zip"
}

variable "memory_size" {
  type    = number
  default = 512
}

variable "timeout_seconds" {
  type    = number
  default = 30
}

variable "reserved_concurrent_executions" {
  type    = number
  default = -1
}

variable "environment_variables" {
  type    = map(string)
  default = {}
}

variable "tags" {
  type    = map(string)
  default = {}
}
