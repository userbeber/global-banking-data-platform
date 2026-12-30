# Declare the supported Terraform CLI range and pin the AWS provider.
terraform {
  required_version = ">= 1.11.0, < 2.0.0"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "= 6.75.0"
    }
  }
}

# Configure the AWS provider region; no resources are created by this block.
provider "aws" {
  # Configure the AWS region for future authorized deployment.
  region = var.aws_region

  # Skip STS credential validation when no AWS resources are enabled.
  skip_credentials_validation = !var.enable_aws_resources

  # Skip EC2 metadata lookup during the local no-resource plan.
  skip_metadata_api_check = !var.enable_aws_resources

  # Skip account-ID lookup during the local no-resource plan.
  skip_requesting_account_id = !var.enable_aws_resources
}
