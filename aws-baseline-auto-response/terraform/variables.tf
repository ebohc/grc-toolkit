variable "region" {
  description = "Home region for the baseline. GuardDuty and Security Hub CSPM are regional, so repeat per region you use."
  type        = string
  default     = "ca-central-1"
}

variable "name_prefix" {
  description = "Prefix for resource names."
  type        = string
  default     = "baseline"
}

variable "alert_email" {
  description = "Email that receives security alerts and budget warnings. AWS sends a confirmation link first."
  type        = string
}

variable "monthly_budget_usd" {
  description = "Monthly spend that triggers a budget alert."
  type        = number
  default     = 10
}

variable "dry_run" {
  description = "When true, the response function reports what it would do and changes nothing. Start here."
  type        = bool
  default     = true
}

variable "min_action_severity" {
  description = "GuardDuty severity at or above which the function acts. GuardDuty rates high severity from 7.0."
  type        = number
  default     = 7
}

variable "alert_min_severity" {
  description = "GuardDuty severity at or above which a finding is sent to the alert email at all."
  type        = number
  default     = 4
}

variable "security_contact" {
  description = "Security contact AWS uses to reach you about abuse or a compromised account."
  type = object({
    name  = string
    title = string
    email = string
    phone = string
  })
}

variable "log_retention_days" {
  description = "Days to keep CloudTrail and Config logs in S3."
  type        = number
  default     = 365
}
