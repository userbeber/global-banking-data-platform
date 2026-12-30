# Create the landing bucket only after explicit opt-in.
resource "aws_s3_bucket" "landing" {
  count  = var.enable_aws_resources ? 1 : 0
  bucket = "${var.name_prefix}-${var.bucket_name_suffix}-landing"

  tags = {
    Project     = "global-banking-data-platform"
    Environment = "development"
    DataZone    = "landing"
    ManagedBy   = "terraform"
  }
}

# Block all public access to the landing bucket.
resource "aws_s3_bucket_public_access_block" "landing" {
  count                   = var.enable_aws_resources ? 1 : 0
  bucket                  = aws_s3_bucket.landing[0].id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# Enable versioning for recoverability and controlled object history.
resource "aws_s3_bucket_versioning" "landing" {
  count  = var.enable_aws_resources ? 1 : 0
  bucket = aws_s3_bucket.landing[0].id

  versioning_configuration {
    status = "Enabled"
  }
}

# Enable server-side encryption with S3-managed keys for the landing bucket.
resource "aws_s3_bucket_server_side_encryption_configuration" "landing" {
  count  = var.enable_aws_resources ? 1 : 0
  bucket = aws_s3_bucket.landing[0].id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

# Deny non-TLS requests to the landing bucket.
resource "aws_s3_bucket_policy" "landing_tls_only" {
  count  = var.enable_aws_resources ? 1 : 0
  bucket = aws_s3_bucket.landing[0].id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Sid       = "DenyInsecureTransport"
      Effect    = "Deny"
      Principal = "*"
      Action    = "s3:*"
      Resource = [
        aws_s3_bucket.landing[0].arn,
        "${aws_s3_bucket.landing[0].arn}/*"
      ]
      Condition = {
        Bool = {
          "aws:SecureTransport" = "false"
        }
      }
    }]
  })
}

# Create the lakehouse bucket only after explicit opt-in.
resource "aws_s3_bucket" "lakehouse" {
  count  = var.enable_aws_resources ? 1 : 0
  bucket = "${var.name_prefix}-${var.bucket_name_suffix}-lakehouse"

  tags = {
    Project     = "global-banking-data-platform"
    Environment = "development"
    DataZone    = "lakehouse"
    ManagedBy   = "terraform"
  }
}

# Block all public access to the lakehouse bucket.
resource "aws_s3_bucket_public_access_block" "lakehouse" {
  count                   = var.enable_aws_resources ? 1 : 0
  bucket                  = aws_s3_bucket.lakehouse[0].id
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# Enable versioning for recoverability and controlled object history.
resource "aws_s3_bucket_versioning" "lakehouse" {
  count  = var.enable_aws_resources ? 1 : 0
  bucket = aws_s3_bucket.lakehouse[0].id

  versioning_configuration {
    status = "Enabled"
  }
}

# Enable server-side encryption with S3-managed keys for the lakehouse bucket.
resource "aws_s3_bucket_server_side_encryption_configuration" "lakehouse" {
  count  = var.enable_aws_resources ? 1 : 0
  bucket = aws_s3_bucket.lakehouse[0].id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

# Deny non-TLS requests to the lakehouse bucket.
resource "aws_s3_bucket_policy" "lakehouse_tls_only" {
  count  = var.enable_aws_resources ? 1 : 0
  bucket = aws_s3_bucket.lakehouse[0].id
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Sid       = "DenyInsecureTransport"
      Effect    = "Deny"
      Principal = "*"
      Action    = "s3:*"
      Resource = [
        aws_s3_bucket.lakehouse[0].arn,
        "${aws_s3_bucket.lakehouse[0].arn}/*"
      ]
      Condition = {
        Bool = {
          "aws:SecureTransport" = "false"
        }
      }
    }]
  })
}
