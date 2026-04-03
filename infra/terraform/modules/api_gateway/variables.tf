variable "name_prefix" {
  type = string
}

variable "access_log_destination_arn" {
  type    = string
  default = null
}

variable "throttling_rate_limit" {
  type    = number
  default = 10
}

variable "throttling_burst_limit" {
  type    = number
  default = 20
}

variable "tags" {
  type    = map(string)
  default = {}
}
