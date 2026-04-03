output "documents_bucket_name" {
  value = module.s3_docs.bucket_name
}

output "name_prefix" {
  value = "${var.project_name}-${var.environment}"
}

