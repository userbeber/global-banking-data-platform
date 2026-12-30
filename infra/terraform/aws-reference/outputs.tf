# Return the landing bucket ARN only when the optional resource exists.
output "landing_bucket_arn" {
  description = "ARN of the optional landing bucket."
  value       = try(aws_s3_bucket.landing[0].arn, null)
}

# Return the lakehouse bucket ARN only when the optional resource exists.
output "lakehouse_bucket_arn" {
  description = "ARN of the optional lakehouse bucket."
  value       = try(aws_s3_bucket.lakehouse[0].arn, null)
}

# Report whether this reference configuration is configured to create resources.
output "aws_resources_enabled" {
  description = "False means the default plan creates no AWS resources."
  value       = var.enable_aws_resources
}
