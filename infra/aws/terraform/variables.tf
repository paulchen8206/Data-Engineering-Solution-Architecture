variable "project_name" {
  type        = string
  description = "Project identifier"
  default     = "data-eng-architecture"
}

variable "environment" {
  type        = string
  description = "Deployment environment"
  default     = "dev"
}

variable "aws_region" {
  type        = string
  description = "AWS region"
  default     = "us-east-1"
}
