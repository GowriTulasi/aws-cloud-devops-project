## EC2-02: Launch an EC2 Instance

### EC2-02.1: Turn on EBS encryption by default for the region (one-time)

Summary: Enabled default Amazon EBS encryption for the us-east-1 region so all newly created volumes and snapshot copies are automatically encrypted.

``` bash
aws ec2 enable-ebs-encryption-by-default
``` 

* *Description:* Activates regional default EBS encryption ("EbsEncryptionByDefault": true), ensuring data at rest is encrypted using the AWS managed KMS key (aws/ebs) without manual configuration per volume.

### EC2-02.2: Look up the latest Amazon Linux 2023 AMI from the public SSM parameter

Summary: Dynamically retrieved the latest Amazon Linux 2023 AMI ID (ami-03bb220679d2049ac) from the public AWS Systems Manager Parameter Store.
``` bash
aws ssm get-parameter --name /aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64 --query Parameter.Value --output text
```

* *Description:* Queries the public SSM parameter path for the latest Amazon Linux 2023 (x86_64) image and outputs the plain-text AMI ID, eliminating hardcoded values that become outdated.

### EC2-02.3: Launch the instance with IMDSv2 required and the instance profile attached

Summary: Launched t3.micro instance lab-web-01 (i-0cba8ef3e13e64c80) in the public subnet with IMDSv2 enforced and the lab-ec2-profile instance profile attached.
``` bash
aws ec2 run-instances --image-id ami-03bb220679d2049ac --instance-type t3.micro --key-name lab-key --subnet-id subnet-0f35c23340033e76e --security-group-ids sg-07701c53a5227e012 --iam-instance-profile Name=lab-ec2-profile --metadata-options HttpTokens=required,HttpEndpoint=enabled --tag-specifications 'ResourceType=instance,Tags=[{Key=Name,Value=lab-web-01}]'
```

* *Description:* Provisions the lab-web-01 EC2 instance using the retrieved AMI ID, key pair, public subnet, and security group while enforcing Instance Metadata Service Version 2 (HttpTokens=required) and attaching lab-ec2-profile for IAM permissions.

### EC2-02.4: Wait for the status checks to pass

Summary: Verified that both system status and instance status checks passed (2/2 checks passed) for i-0cba8ef3e13e64c80.
``` bash
aws ec2 wait instance-status-ok --instance-ids i-0cba8ef3e13e64c80
```

* *Description:* Waits until AWS underlying hardware checks and operating system network reachability checks both report healthy, confirming the instance is fully booted and ready for access.

### EC2-02.5: Connect with SSH or Session Manager

Summary: Verified connectivity to lab-web-01 (i-0cba8ef3e13e64c80) using SSH or AWS Systems Manager Session Manager.

``` bash
ssh -i lab-key.pem ec2-user@<public-ip>
aws ssm start-session --target i-0cba8ef3e13e64c80
```

* *Description:* Establishes shell access to the instance either via SSH using the lab-key.pem private key over port 22 or via an IAM-authenticated Session Manager tunnel using the attached lab-ec2-profile (requires the Session Manager plugin locally).
