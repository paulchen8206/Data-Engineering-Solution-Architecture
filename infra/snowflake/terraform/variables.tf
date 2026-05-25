variable "project_name" {
  type        = string
  description = "Project identifier"
  default     = "dataengarchitecture"
}

variable "environment" {
  type        = string
  description = "Deployment environment"
  default     = "dev"
}

variable "snowflake_role" {
  type        = string
  description = "Snowflake role used by Terraform"
  default     = "SYSADMIN"
}
