# Tagging standards (cost allocation)

## Required tags
- `project`
- `env`
- `owner`
- `system`
- `cost_center`
- `business_unit`

## Evidence
- Terraform merges required tags into `common_tags`: `infra/terraform/main.tf`
- Env examples set `tag_*` values: `infra/terraform/envs/*.tfvars.example`

