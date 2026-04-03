locals {
  name_prefix = "${var.project_name}-${var.environment}"
  common_tags = merge(
    var.tags,
    {
      project       = var.project_name
      env           = var.environment
      owner         = var.tag_owner
      system        = var.tag_system
      cost_center   = var.tag_cost_center
      business_unit = var.tag_business_unit
    }
  )
}

module "s3_docs" {
  source      = "./modules/s3_docs"
  bucket_name = var.source_documents_bucket
  kms_key_id  = module.kms.key_arn
  tags        = local.common_tags
}

module "observability" {
  source            = "./modules/observability"
  name_prefix       = local.name_prefix
  log_retention_days = var.log_retention_days
  tags              = local.common_tags
}

# The remaining modules are intentionally minimal scaffolds to be wired as the platform evolves.
module "kms" {
  source      = "./modules/kms"
  name_prefix = local.name_prefix
  tags        = local.common_tags
}

module "iam" {
  source      = "./modules/iam"
  name_prefix = local.name_prefix
  aws_region  = var.aws_region
  documents_bucket_arn = module.s3_docs.bucket_arn
  embed_model_id       = var.embedding_model_id
  generation_model_id  = var.generation_model_id
  tags        = local.common_tags
}

module "opensearch" {
  source        = "./modules/opensearch"
  name_prefix   = local.name_prefix
  index_name    = var.vector_index_name
  tags          = local.common_tags
}

module "lambda_function" {
  source              = "./modules/lambda_function"
  name_prefix         = local.name_prefix
  role_arn            = module.iam.lambda_role_arn
  memory_size         = var.lambda_memory_mb
  timeout_seconds     = var.lambda_timeout_seconds
  reserved_concurrent_executions = var.lambda_reserved_concurrency
  environment_variables = {
    APP_ENV             = var.environment
    AWS_REGION          = var.aws_region
    BEDROCK_EMBED_MODEL_ID = var.embedding_model_id
    BEDROCK_GENERATION_MODEL_ID = var.generation_model_id
    MAX_TOP_K           = tostring(var.max_top_k)
    MAX_QUESTION_CHARS  = tostring(var.max_question_chars)
    MAX_DOC_CHARS       = tostring(var.max_doc_chars)
  }
  tags                = local.common_tags
}

module "api_gateway" {
  source      = "./modules/api_gateway"
  name_prefix = local.name_prefix
  access_log_destination_arn = module.observability.apigw_access_log_group_arn
  throttling_rate_limit      = var.apigw_throttling_rate_limit
  throttling_burst_limit     = var.apigw_throttling_burst_limit
  tags        = local.common_tags
}
