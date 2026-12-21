output "alert_topic_arn" {
  value = aws_sns_topic.alerts.arn
}

output "audit_log_bucket" {
  value = aws_s3_bucket.logs.id
}

output "guardduty_detector_id" {
  value = aws_guardduty_detector.main.id
}

output "quarantine_function" {
  value = aws_lambda_function.quarantine.function_name
}

output "dry_run" {
  description = "Reminder of the response mode. Switch to false only after reviewing two weeks of dry-run alerts."
  value       = var.dry_run
}
