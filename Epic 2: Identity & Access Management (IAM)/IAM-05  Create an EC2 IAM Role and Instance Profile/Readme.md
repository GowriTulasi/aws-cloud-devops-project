## IAM-05: Create an EC2 IAM Role and Instance Profile

### IAM-05.1: Write the EC2 Trust Policy (ec2-trust.json)
*Summary:* Authored an IAM trust policy allowing the AWS EC2 service (https://amazonaws.com) to assume the role via temporary security credentials.
* *Trust Policy File:* [ec2-trust.json](./ec2-trust.json)
* *Description:* Grants sts:AssumeRole permission exclusively to the EC2 service principal so EC2 instances can obtain temporary credentials without storing static AWS access keys.


### IAM-05.2: Create the Role and Attach the SSM Policy
*Summary:* Created lab-ec2-role and attached AmazonSSMManagedInstanceCore to enable secure, keyless remote management via AWS Systems Manager.

``` bash
  aws iam create-role --role-name lab-ec2-role --assume-role-policy-document file://ec2-trust.json
  aws iam attach-role-policy --role-name lab-ec2-role --policy-arn arn:aws:iam::aws:policy/AmazonSSMManagedInstanceCore
```  
* *Description:* Registers the IAM role with the EC2 trust relationship and binds the AWS-managed SSM core policy so instances using this role can connect to Session Manager and Fleet Manager without SSH keys or open inbound ports.

### IAM-05.3: Create an Instance Profile and Add the Role
*Summary:* Created the lab-ec2-profile instance profile container and linked lab-ec2-role to make the role attachable to EC2 instances via the CLI.

```  bash
  aws iam create-instance-profile --instance-profile-name lab-ec2-profile
  aws iam add-role-to-instance-profile --instance-profile-name lab-ec2-profile --role-name lab-ec2-role
```  
* *Description:* Explicitly builds the EC2 instance profile wrapper (which the AWS Console creates automatically) and attaches lab-ec2-role inside it.


### IAM-05.4: Attach the Profile to an EC2 Instance & Verify (Pending EC2-02)
*Summary:* Deferred instance profile association and Systems Manager Fleet Manager verification until the public EC2 instance is launched in EC2-02.
*  (To be executed post EC2-02):*
  ``` bash
  aws ec2 associate-iam-instance-profile --instance-id <instance-id> --iam-instance-profile Name=lab-ec2-profile
```  
* *Verification Plan:* Once attached to the EC2-02 instance, confirm the node registers as *Online* in *Systems Manager Fleet Manager* and verify aws sts get-caller-identity returns assumed-role/lab-ec2-role/<instance-id>.
