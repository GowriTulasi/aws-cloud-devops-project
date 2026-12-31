# EC2-05: Allocate and Associate an Elastic IP

## Description
This task demonstrates how to provision a static public IPv4 address (Elastic IP) in AWS, attach it to an existing EC2 instance (EC2-02), and verify IP persistence across instance stop/start cycles using the AWS CLI.

### EC2-05.1: Allocate an Elastic IP
Allocated a new static public IPv4 address scoped to the VPC domain.

```  bash
  aws ec2 allocate-address --domain vpc
```  

### EC2-05.2: Associate the Elastic IP with the Instance
Attached the newly allocated Elastic IP to the target EC2 instance so all inbound/outbound public traffic uses the static IP.
``` bash
  aws ec2 associate-address --instance-id <instance-id> --allocation-id <eipalloc-id>
```  

### EC2-05.3: Verify IP Persistence Across Stop/Start
Stopped and restarted the EC2 instance to confirm that the Elastic IP remains attached and unchanged (unlike default dynamic public IPs, which change upon stopping an instance).

```  bash
  aws ec2 stop-instances --instance-ids <instance-id>
  aws ec2 wait instance-stopped --instance-ids <instance-id>
  aws ec2 start-instances --instance-ids <instance-id>
``` 

## Verification & Cleanup (Best Practices)
* *Verification:* Checked via the AWS Console (*EC2 > Elastic IPs*) and CLI that the Elastic IP remained associated with the instance after rebooting.
* *Cost Management & Cleanup:* AWS charges for public IPv4 addresses (both attached and unattached). To clean up resources:

* *NOTE :
  1. *Disassociate* the IP first (an Elastic IP cannot be released while associated with an instance):
    ``` bash
     aws ec2 disassociate-address --association-id <eipassoc-id>
    ``` 
  2. *Release* the Elastic IP back to the AWS pool:
    ``` bash
     aws ec2 release-address --allocation-id <eipalloc-id>
    ```
