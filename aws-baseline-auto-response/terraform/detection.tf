# Detection: GuardDuty finds threats. Security Hub CSPM (the posture service AWS
# called Security Hub until 2025) scores the account against two benchmarks and
# collects every finding in one place. AWS's newer Security Hub builds on it.

resource "aws_guardduty_detector" "main" {
  #checkov:skip=CKV2_AWS_3:Single account, no AWS Organization. Multi-account rollout is listed in findings.
  enable                       = true
  finding_publishing_frequency = "FIFTEEN_MINUTES"
}

resource "aws_securityhub_account" "main" {
  enable_default_standards  = false
  auto_enable_controls      = true
  control_finding_generator = "SECURITY_CONTROL"

  depends_on = [aws_config_configuration_recorder_status.main]
}

resource "aws_securityhub_standards_subscription" "fsbp" {
  standards_arn = "arn:${local.partition}:securityhub:${local.region}::standards/aws-foundational-security-best-practices/v/1.0.0"
  depends_on    = [aws_securityhub_account.main]
}

resource "aws_securityhub_standards_subscription" "cis" {
  standards_arn = "arn:${local.partition}:securityhub:${local.region}::standards/cis-aws-foundations-benchmark/v/5.0.0"
  depends_on    = [aws_securityhub_account.main]
}
