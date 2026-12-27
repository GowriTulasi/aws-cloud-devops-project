## IAM-04: Attach the IAM Policy and Test Allowed vs Denied Actions

### IAM-04.1: Attach the Policy to the Group (Best Practice)
*Summary:* Attached the custom EC2ConsoleReadOnly policy to the ec2-readonly IAM group to enforce scalable, role-based access management.
 ``` bash
  aws iam attach-group-policy --group-name ec2-readonly --policy-arn arn:aws:iam::<account-id>:policy/EC2ConsoleReadOnly
  ```
* *Description:* Binds the least-privilege read-only policy at the group level rather than to individual users so permissions remain centralized and easy to audit.


### IAM-04.2: Show Direct Attachment to the User, Then Detach It
*Summary:* Demonstrated direct user policy attachment and immediately detached it to avoid fragmented, hard-to-maintain permissions.
  ```bash
  aws iam attach-user-policy --user-name lab-user-01 --policy-arn <policy-arn>
  aws iam detach-user-policy --user-name lab-user-01 --policy-arn <policy-arn>
```  
* *Description:* Temporarily attaches EC2ConsoleReadOnly directly to lab-user-01 as required by the task, then removes it to reinforce that permissions should always be inherited through IAM groups.


### IAM-04.3: Simulate Allowed and Denied Actions
*Summary:* Validated effective IAM permissions using the AWS IAM Policy Simulator before executing live API calls.
``` bash
  aws iam simulate-principal-policy --policy-source-arn arn:aws:iam::<account-id>:user/lab-user-01 --action-names ec2:DescribeInstances ec2:StopInstances
```  
* *Description:* Simulates EC2 read and write actions against lab-user-01, confirming that ec2:DescribeInstances evaluates to allowed while ec2:StopInstances evaluates to implicitDeny.


### IAM-04.4: Test for Real as the User
*Summary:* Verified live CLI enforcement by confirming read commands succeed and destructive stop commands fail with UnauthorizedOperation.
``` bash
  aws ec2 describe-instances --profile lab-user-01
  aws ec2 stop-instances --instance-ids <instance-id> --profile lab-user-01
```  
* *Description:* Runs real API requests as lab-user-01; describe-instances returns "Reservations": [] (confirming read access), while stop-instances is blocked with an UnauthorizedOperation error (confirming write protection).
