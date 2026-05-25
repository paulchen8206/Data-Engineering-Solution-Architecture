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

variable "azure_location" {
  type        = string
  description = "Azure region"
  default     = "eastus"
}
