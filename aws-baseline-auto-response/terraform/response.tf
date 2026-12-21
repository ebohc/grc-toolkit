# Response: GuardDuty finding -> EventBridge -> quarantine Lambda -> SNS email.

resource "aws_sns_topic" "alerts" {
  name              = "${var.name_prefix}-security-alerts"
  kms_master_key_id = aws_kms_key.logs.arn
}

resource "aws_sns_topic_policy" "alerts" {
  arn = aws_sns_topic.alerts.arn
  policy = jsonencode({
    Version = "2012-10-17"
    Statement = [{
      Sid       = "CloudWatchAlarmsPublish"
      Effect    = "Allow"
      Principal = { Service = "cloudwatch.amazonaws.com" }
      Action    = "sns:Publish"
      Resource  = aws_sns_topic.alerts.arn
      Condition = { StringEquals = { "aws:SourceAccount" = local.account_id } }
    }]
  })
}

resource "aws_sns_topic_subscription" "email" {
  topic_arn = aws_sns_topic.alerts.arn
  protocol  = "email"
  endpoint  = var.alert_email
}

data "archive_file" "quarantine" {
  type        = "zip"
  source_file = "${path.module}/../lambda/quarantine.py"
  output_path = "${path.module}/build/quarantine.zip"
}

data "aws_iam_policy_document" "lambda_assume" {
  statement {
    actions = ["sts:AssumeRole"]
    principals {
      type        = "Service"
      identifiers = ["lambda.amazonaws.com"]
    }
  }
}

resource "aws_iam_role" "quarantine" {
  name               = "${var.name_prefix}-quarantine"
  assume_role_policy = data.aws_iam_policy_document.lambda_assume.json
}

data "aws_iam_policy_document" "quarantine" {
  statement {
    sid = "ReadOnlyLookups"
    actions = [
      "ec2:DescribeInstances",
      "ec2:DescribeSecurityGroups",
    ]
    resources = ["*"]
  }

  statement {
    sid = "ContainInstances"
    actions = [
      "ec2:CreateSecurityGroup",
      "ec2:RevokeSecurityGroupEgress",
      "ec2:RevokeSecurityGroupIngress",
      "ec2:ModifyNetworkInterfaceAttribute",
      "ec2:ModifyInstanceAttribute",
      "ec2:CreateSnapshot",
      "ec2:CreateTags",
    ]
    resources = [
      "arn:${local.partition}:ec2:${local.region}:${local.account_id}:*",
      "arn:${local.partition}:ec2:${local.region}::snapshot/*",
    ]
  }

  statement {
    sid       = "DeactivateUserKeys"
    actions   = ["iam:ListAccessKeys", "iam:UpdateAccessKey", "iam:TagUser"]
    resources = ["arn:${local.partition}:iam::${local.account_id}:user/*"]
  }

  statement {
    sid       = "Alert"
    actions   = ["sns:Publish"]
    resources = [aws_sns_topic.alerts.arn]
  }

  statement {
    sid       = "UseKeyForAlerts"
    actions   = ["kms:GenerateDataKey", "kms:Decrypt"]
    resources = [aws_kms_key.logs.arn]
  }

  statement {
    sid       = "WriteOwnLogs"
    actions   = ["logs:CreateLogStream", "logs:PutLogEvents"]
    resources = ["${aws_cloudwatch_log_group.quarantine.arn}:*"]
  }

  statement {
    sid       = "Tracing"
    actions   = ["xray:PutTraceSegments", "xray:PutTelemetryRecords"]
    resources = ["*"]
  }
}

resource "aws_iam_role_policy" "quarantine" {
  role   = aws_iam_role.quarantine.id
  policy = data.aws_iam_policy_document.quarantine.json
}

resource "aws_cloudwatch_log_group" "quarantine" {
  name              = "/aws/lambda/${var.name_prefix}-quarantine"
  retention_in_days = 365
  kms_key_id        = aws_kms_key.logs.arn
}

resource "aws_lambda_function" "quarantine" {
  #checkov:skip=CKV_AWS_117:Calls only AWS APIs. Running in a VPC would add NAT or endpoint cost with no reduction in exposure.
  #checkov:skip=CKV_AWS_272:Single maintainer and Terraform deploys from version control. Add code signing when a second deployer exists.
  function_name                  = "${var.name_prefix}-quarantine"
  role                           = aws_iam_role.quarantine.arn
  runtime                        = "python3.13"
  handler                        = "quarantine.handler"
  filename                       = data.archive_file.quarantine.output_path
  source_code_hash               = data.archive_file.quarantine.output_base64sha256
  timeout                        = 120
  memory_size                    = 256
  reserved_concurrent_executions = 5
  kms_key_arn                    = aws_kms_key.logs.arn

  environment {
    variables = {
      DRY_RUN             = tostring(var.dry_run)
      MIN_ACTION_SEVERITY = tostring(var.min_action_severity)
      ALERT_TOPIC_ARN     = aws_sns_topic.alerts.arn
      ACT_ON_SAMPLES      = "false"
    }
  }

  tracing_config {
    mode = "Active"
  }

  # If the function fails after retries, the event goes to the alert topic so a
  # person still sees the finding.
  dead_letter_config {
    target_arn = aws_sns_topic.alerts.arn
  }

  depends_on = [aws_cloudwatch_log_group.quarantine, aws_iam_role_policy.quarantine]
}

resource "aws_cloudwatch_event_rule" "guardduty" {
  name        = "${var.name_prefix}-guardduty-findings"
  description = "GuardDuty findings at or above the alert severity"
  event_pattern = jsonencode({
    source        = ["aws.guardduty"]
    "detail-type" = ["GuardDuty Finding"]
    detail = {
      severity = [{ numeric = [">=", var.alert_min_severity] }]
    }
  })
}

resource "aws_cloudwatch_event_target" "quarantine" {
  rule = aws_cloudwatch_event_rule.guardduty.name
  arn  = aws_lambda_function.quarantine.arn

  retry_policy {
    maximum_retry_attempts       = 4
    maximum_event_age_in_seconds = 3600
  }
}

resource "aws_lambda_permission" "events" {
  statement_id  = "AllowEventBridge"
  action        = "lambda:InvokeFunction"
  function_name = aws_lambda_function.quarantine.function_name
  principal     = "events.amazonaws.com"
  source_arn    = aws_cloudwatch_event_rule.guardduty.arn
}
