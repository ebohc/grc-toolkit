# Account-wide settings. Each one closes a gap Security Hub CSPM reports on a new account.

# Security Hub CSPM control IAM.7 and the CIS password controls. Only matters while
# IAM users exist. The target state is no IAM users, with people signing in
# through IAM Identity Center.
resource "aws_iam_account_password_policy" "strict" {
  #checkov:skip=CKV_AWS_9:Forced expiry dropped on purpose. NIST SP 800-63B and CIS v3 advise against routine rotation. Rotate on compromise instead.
  minimum_password_length        = 14
  require_lowercase_characters   = true
  require_uppercase_characters   = true
  require_numbers                = true
  require_symbols                = true
  allow_users_to_change_password = true
  password_reuse_prevention      = 24
  max_password_age               = 0
}

# S3.1: block public access for every bucket in the account, present and future.
resource "aws_s3_account_public_access_block" "all" {
  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}

# EC2.7: encrypt every new EBS volume and snapshot in this region.
resource "aws_ebs_encryption_by_default" "on" {
  enabled = true
}

# IAM.28: find resources shared outside the account.
resource "aws_accessanalyzer_analyzer" "account" {
  analyzer_name = "${var.name_prefix}-external-access"
  type          = "ACCOUNT"
}

# Account.1: give AWS a security contact other than the root email.
resource "aws_account_alternate_contact" "security" {
  alternate_contact_type = "SECURITY"
  name                   = var.security_contact.name
  title                  = var.security_contact.title
  email_address          = var.security_contact.email
  phone_number           = var.security_contact.phone
}

# A cost alarm is a security control on a personal or small account. Stolen
# keys are most often used to mine cryptocurrency, and the bill is the first sign.
resource "aws_budgets_budget" "monthly" {
  name         = "${var.name_prefix}-monthly"
  budget_type  = "COST"
  limit_amount = tostring(var.monthly_budget_usd)
  limit_unit   = "USD"
  time_unit    = "MONTHLY"

  notification {
    comparison_operator        = "GREATER_THAN"
    threshold                  = 80
    threshold_type             = "PERCENTAGE"
    notification_type          = "ACTUAL"
    subscriber_email_addresses = [var.alert_email]
  }

  notification {
    comparison_operator        = "GREATER_THAN"
    threshold                  = 100
    threshold_type             = "PERCENTAGE"
    notification_type          = "FORECASTED"
    subscriber_email_addresses = [var.alert_email]
  }
}
