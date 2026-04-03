variable "name_prefix" {
  type = string
}

variable "index_name" {
  type = string
}

variable "tags" {
  type    = map(string)
  default = {}
}

