
## IAM-03: Create a Custom Least-Privilege IAM Policy

### IAM-03.1: Write the Policy Document (ec2-readonly.json)
*Summary:* Authored a custom least-privilege JSON policy restricting read-only visibility strictly to EC2, ELB, and specific CloudWatch metrics.
* *Policy File:* [ec2-readonly.json](./ec2-readonly.json)
* *Comparison with AmazonEC2ReadOnlyAccess:*
  * *Tighter CloudWatch Scope:* Limits CloudWatch permissions strictly to GetMetricData and ListMetrics, unlike AWS's managed policy which grants broad cloudwatch:* read access.
  * *No Auto Scaling Access:* Excludes autoscaling:Describe* permissions included in the AWS-managed policy to enforce strict least-privilege boundaries.

---

### IAM-03.2: Validate the Policy with IAM Access Analyzer
*Summary:* Verified policy syntax and security best practices using IAM Access Analyzer prior to deployment.
* *Command:*
  bash
  aws accessanalyzer validate-policy --policy-type IDENTITY_POLICY --policy-document file://ec2-readonly.json
  
* *Description:* Scans the JSON policy document to confirm valid IAM grammar and ensure no overly permissive statements or security warnings exist.

---

### IAM-03.3: Create the Managed Policy
*Summary:* Registered the validated policy document as a reusable customer-managed policy (EC2ConsoleReadOnly) in AWS IAM.
* *Command:*
  bash
  aws iam create-policy --policy-name EC2ConsoleReadOnly --policy-document file://ec2-readonly.json
  
* *Description:* Creates the custom policy inside IAM so it can be cleanly attached to groups and audited across the account.
