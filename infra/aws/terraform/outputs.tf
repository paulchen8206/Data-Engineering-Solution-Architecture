output "data_lake_bucket_name" {
  value       = aws_s3_bucket.data_lake.bucket
  description = "S3 bucket name for data lake storage"
}
