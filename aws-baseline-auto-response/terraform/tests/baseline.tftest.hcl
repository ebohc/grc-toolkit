# Plans the whole baseline against a mocked AWS provider and checks the
# settings an auditor would ask about. No AWS account or credentials needed.

mock_provider "aws" {
  mock_data "aws_caller_identity" {
    defaults = { account_id = "111122223333" }
  }
  mock_data "aws_partition" {
    defaults = { partition = "aws" }
  }
  mock_data "aws_region" {
    defaults = { region = "ca-central-1" }
  }
  mock_data "aws_iam_policy_document" {
    defaults = { json = "{\"Version\":\"2012-10-17\",\"Statement\":[]}" }
  }
}

variables {
  alert_email = "security@example.com"
  security_contact = {
    name  = "Security Team"
    title = "Security Lead"
    email = "security@example.com"
    phone = "+1-555-0100"
  }
}

run "trail_covers_every_region_and_can_be_verified" {
  command = plan

  assert {
    condition     = aws_cloudtrail.main.is_multi_region_trail && aws_cloudtrail.main.include_global_service_events
    error_message = "CloudTrail must log every region and global services."
  }
  assert {
    condition     = aws_cloudtrail.main.enable_log_file_validation
    error_message = "Log file validation must be on so tampering is detectable."
  }
}

run "log_bucket_is_private_versioned_and_encrypted" {
  command = plan

  assert {
    condition = alltrue([
      aws_s3_bucket_public_access_block.logs.block_public_acls,
      aws_s3_bucket_public_access_block.logs.block_public_policy,
      aws_s3_bucket_public_access_block.logs.ignore_public_acls,
      aws_s3_bucket_public_access_block.logs.restrict_public_buckets,
    ])
    error_message = "The audit log bucket must block all public access."
  }
  assert {
    condition     = aws_s3_bucket_versioning.logs.versioning_configuration[0].status == "Enabled"
    error_message = "The audit log bucket must keep versions so deleted logs can be recovered."
  }
  assert {
    condition     = one(one(aws_s3_bucket_server_side_encryption_configuration.logs.rule).apply_server_side_encryption_by_default).sse_algorithm == "aws:kms"
    error_message = "The audit log bucket must use KMS encryption."
  }
}

run "account_wide_guardrails_are_on" {
  command = plan

  assert {
    condition     = aws_s3_account_public_access_block.all.block_public_policy && aws_s3_account_public_access_block.all.restrict_public_buckets
    error_message = "Account-level S3 public access block must be on."
  }
  assert {
    condition     = aws_ebs_encryption_by_default.on.enabled
    error_message = "EBS encryption by default must be on."
  }
  assert {
    condition     = aws_iam_account_password_policy.strict.minimum_password_length >= 14 && aws_iam_account_password_policy.strict.password_reuse_prevention >= 24
    error_message = "Password policy must meet the CIS minimums."
  }
  assert {
    condition     = aws_kms_key.logs.enable_key_rotation
    error_message = "The KMS key must rotate."
  }
}

run "both_benchmarks_are_subscribed" {
  command = plan

  assert {
    condition     = endswith(aws_securityhub_standards_subscription.cis.standards_arn, "cis-aws-foundations-benchmark/v/5.0.0")
    error_message = "Security Hub CSPM must run CIS AWS Foundations v5.0.0."
  }
  assert {
    condition     = endswith(aws_securityhub_standards_subscription.fsbp.standards_arn, "aws-foundational-security-best-practices/v/1.0.0")
    error_message = "Security Hub CSPM must run AWS Foundational Security Best Practices."
  }
  assert {
    condition     = aws_guardduty_detector.main.enable
    error_message = "GuardDuty must be on."
  }
}

run "response_starts_in_dry_run" {
  command = plan

  assert {
    condition     = aws_lambda_function.quarantine.environment[0].variables["DRY_RUN"] == "true"
    error_message = "The response function must default to dry run."
  }
  assert {
    condition     = aws_lambda_function.quarantine.environment[0].variables["ACT_ON_SAMPLES"] == "false"
    error_message = "Sample findings must never trigger containment."
  }
  assert {
    condition     = jsondecode(aws_cloudwatch_event_rule.guardduty.event_pattern).detail.severity[0].numeric[1] == 4
    error_message = "Findings of severity 4 and above must reach the function."
  }
}

run "switching_off_dry_run_is_explicit" {
  command = plan

  variables {
    dry_run = false
  }

  assert {
    condition     = aws_lambda_function.quarantine.environment[0].variables["DRY_RUN"] == "false"
    error_message = "Setting dry_run = false must reach the function."
  }
}
