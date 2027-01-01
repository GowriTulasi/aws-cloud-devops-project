# EC2-10 Create an AMI from an EC2 Instance

Created a custom Amazon Machine Image (ami-0e27c691702b7b18e) from a configured EC2 instance (i-0cba8ef3e13e64c80), verified image availability, launched a test instance (i-0087cb7f02aa54832) to confirm the web application worked, and cleaned up all temporary test resources.


### EC2-10.1: Create an AMI from the Configured Instance

Summary: Created a custom Amazon Machine Image from the configured EC2 instance without rebooting it.

``` bash
aws ec2 create-image \
  --instance-id <instance-id> \
  --name "lab-web-ami-\$(date +%Y%m%d)" \
  --description "Configured web app baseline" \
  --no-reboot
```

* Description: Executed the command against instance i-0cba8ef3e13e64c80 to capture its root volume and configuration into ami-0e27c691702b7b18e while keeping the source server online via --no-reboot.



### EC2-10.2: Wait Until the Image Is Available

Summary: Polled the AMI state until AWS completed the backing snapshot and marked the image as available.

``` bash
aws ec2 wait image-available --image-ids <ami-id>
```

* Description: Waited for ami-0e27c691702b7b18e to finish transitioning from pending to available and verified its final state using describe-images so it was ready to launch a test instance.



### EC2-10.3: Launch a Test Instance from the AMI and Confirm the App Works

Summary: Launched a test EC2 instance from the newly created AMI and verified that the sample web application loaded over HTTP.


``` bash
aws ec2 run-instances \
  --image-id <ami-id> \
  --instance-type t3.micro \
  --subnet-id <subnet-id> \
  --security-group-ids <security-group-id> \
  --associate-public-ip-address \
  --tag-specifications 'ResourceType=instance,Tags=[{Key=Name,Value=lab-ami-test}]'
```


* Description: Launched test instance i-0087cb7f02aa54832 from ami-0e27c691702b7b18e in subnet subnet-0c1c6b0e832f48155 with security group sg-00be0c333ba9a2f2e, then accessed http://13.223.204.242 in the browser and confirmed the response
  
  ``` 
  Hello from Sample App behind Nginx on EC2!.
  ```


### EC2-10.4: Cleanup When Finished (Deregister AMI and Delete Snapshots)

Summary: Terminated the test instance, deregistered the custom AMI, and deleted its associated EBS snapshot to avoid ongoing billing.

``` bash
aws ec2 deregister-image --image-id <ami-id>
aws ec2 delete-snapshot --snapshot-id <snap-id>
```

* Description: Terminated the temporary test instance (i-0087cb7f02aa54832), deregistered ami-0e27c691702b7b18e, and explicitly deleted its backing EBS snapshot since deregistering an AMI does not automatically remove snapshots.


### Best Practice

* *Snapshot Billing Awareness:* Deregistering an AMI only removes the image registration; always run aws ec2 delete-snapshot afterward so orphaned EBS snapshots do not continue incurring storage charges.
* *File System Integrity:* Using --no-reboot avoids downtime on live servers, whereas omitting --no-reboot ensures strict file system consistency during snapshot capture.

