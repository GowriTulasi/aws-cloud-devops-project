### IAM-03.1  Write the policy document (ec2-readonly.json)
Defines least-privilege read-only permissions in [ec2-readonly.json](./ec2-readonly.json) so users can view EC2 instances, load balancers, and CloudWatch metrics without making any changes.
``` bash
{
  "Version": "2012-10-17",
  "Statement": [{
    "Effect": "Allow",
    "Action": ["ec2:Describe*", "elasticloadbalancing:Describe*", "cloudwatch:GetMetricData", "cloudwatch:ListMetrics"],
    "Resource": "*"
  }]
}
```
*Comparison with AWS Managed AmazonEC2ReadOnlyAccess:*
* *Tighter CloudWatch scope:* AmazonEC2ReadOnlyAccess grants broad cloudwatch:* read actions, whereas this custom policy restricts CloudWatch strictly to GetMetricData and ListMetrics.
* *No Auto Scaling access:* AWS's built-in policy includes autoscaling:Describe*, while our custom policy limits visibility strictly to EC2, ELB, and CloudWatch

### IAM-03.2  Validate the policy with IAM Access Analyzer
Checks the JSON file with IAM Access Analyzer to catch syntax errors or overly broad permissions before uploading it to AWS.
``` 
aws accessanalyzer validate-policy --policy-type IDENTITY_POLICY --policy-document file://ec2-readonly.json
```
### IAM-03.3  Create the managed policy
Registers the validated JSON file as a reusable customer-managed policy (EC2ConsoleReadOnly) inside AWS IAM.
```
aws iam create-policy --policy-name EC2ConsoleReadOnly --policy-document file://ec2-readonly.json
```

### Verify
Access Analyzer returns no errors or security warnings. The policy ARN is recorded in the ticket.
