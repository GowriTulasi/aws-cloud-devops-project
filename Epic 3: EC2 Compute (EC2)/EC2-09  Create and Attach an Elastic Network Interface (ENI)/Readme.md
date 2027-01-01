# EC2-09 Create and Attach an Elastic Network Interface (ENI)

Created a secondary Elastic Network Interface (eni-0c021b327c42ab79c) in the same Availability Zone as an existing EC2 instance (i-0cba8ef3e13e64c80), attached it as a second network interface, verified OS-level IP configuration, and cleanly detached and deleted the ENI after testing.


### EC2-09.1: Create the ENI in a Subnet in the Same AZ as the Instance

Summary: Created a secondary Elastic Network Interface (lab-eni) in the target subnet (subnet-0c1c6b0e832f48155) with the web-sg security group attached.

``` bash
aws ec2 create-network-interface \
  --subnet-id subnet-0c1c6b0e832f48155 \
  --groups sg-00be0c333ba9a2f2e \
  --description lab-eni
```

* Description: Provisions eni-0c021b327c42ab79c with private IPv4 address 10.0.1.249 inside the same Availability Zone (us-east-1a) as the target EC2 instance so it can be attached cleanly.

### EC2-09.2: Attach It as the Second Interface

Summary: Attached the newly created ENI to the running EC2 instance (i-0cba8ef3e13e64c80) as a secondary interface at device-index 1.

``` bash
aws ec2 attach-network-interface \
  --network-interface-id eni-0c021b327c42ab79c \
  --instance-id i-0cba8ef3e13e64c80 \
  --device-index 1
```

* Description: Binds eni-0c021b327c42ab79c to the EC2 instance alongside the primary network interface (device-index 0), generating attachment ID eni-attach-0f602f28571965c8a.


### EC2-09.3: Confirm the Interface Inside the OS

Summary: Connected to the EC2 instance via AWS Systems Manager Session Manager and inspected network interfaces to verify OS-level recognition.

``` bash
ip -br addr
```

* Description: Confirmed that Amazon Linux 2023 *automatically detected and configured* the secondary ENI (ens6 with IP 10.0.1.249/24 and state UP) alongside the primary interface (ens5 with IP 10.0.1.61/24), requiring no manual network configuration.


### EC2-09.4: Detach and Delete the ENI After the Test

Summary: Detached the secondary ENI from the EC2 instance and permanently deleted it to avoid leaving unused network resources.

``` bash
aws ec2 detach-network-interface \
  --attachment-id eni-attach-0f602f28571965c8a

aws ec2 delete-network-interface \
  --network-interface-id eni-0c021b327c42ab79c
```
* Description: Releases eni-0c021b327c42ab79c from i-0cba8ef3e13e64c80 and removes it from the VPC once testing is complete.


### Best Practice

* *Availability Zone & Portability:* An ENI can only attach to an instance in the *same Availability Zone*. When moved to another instance in the same AZ, the ENI retains its private IPv4 address, MAC address, and attached security groups.
