# Select the target AWS region for a future explicitly authorized deployment.
variable "aws_region" {
  description = "AWS region for the optional S3 reference resources."
  type        = string
  default     = "us-east-1"
}

# Set a stable prefix for future resource names.
variable "name_prefix" {
  description = "Lowercase prefix for Global Banking Group infrastructure."
  type        = string
  default     = "global-banking-dev"
}

# Require a unique suffix before resources can be enabled.
variable "bucket_name_suffix" {
  description = "Globally unique lowercase suffix; replace before enabling AWS resources."
  type        = string
  default     = "replace-before-apply"

  validation {
    condition     = can(regex("^[a-z0-9-]{3,30}$", var.bucket_name_suffix))
    error_message = "Use 3-30 lowercase letters, numbers or hyphens for the unique suffix."
  }
}

# Disable all managed AWS resources by default to prevent accidental charges.
variable "enable_aws_resources" {
  description = "Must remain false unless AWS account, cost and deployment are separately approved."
  type        = bool
  default     = false
}
