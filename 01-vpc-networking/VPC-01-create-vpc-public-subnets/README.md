### VPC-01.1  Create the VPC
 Created a custom VPC (lab-vpc) with CIDR `10.0.0.0/16` to avoid IP conflicts for future VPC peering.
 
 ``` bash

aws ec2 create-vpc --cidr-block 10.0.0.0/16 --tag-specifications 'ResourceType=vpc,Tags=[{Key=Name,Value=lab-vpc}]'
```

### VPC-01.2  Enable DNS hostnames on the VPC
 Enabled DNS hostnames so EC2 instances launched inside lab-vpc receive public DNS names and resolve AWS managed services.
``` bash
aws ec2 modify-vpc-attribute --vpc-id vpc-01ca1e18aa5fb468e --enable-dns-hostnames '{"Value":true}'
```
### VPC-01.3  Create two public subnets in different Availability Zones 
Two AZs are needed later for the load balancer (ELB-01) and for high availability
``` bash
aws ec2 create-subnet --vpc-id vpc-01ca1e18aa5fb468e --cidr-block 10.0.1.0/24 --availability-zone us-east-1a --tag-specifications 'ResourceType=subnet,Tags=[{Key=Name,Value=public-a}]'
aws ec2 create-subnet --vpc-id vpc-01ca1e18aa5fb468e --cidr-block 10.0.2.0/24 --availability-zone us-east-1b --tag-specifications 'ResourceType=subnet,Tags=[{Key=Name,Value=public-b}]'
```
### VPC-01.4  Create and attach an Internet Gateway
 Created and attached an Internet Gateway (lab-igw) to give the VPC a path to send and receive traffic from the internet.
``` bash
aws ec2 create-internet-gateway --tag-specifications 'ResourceType=internet-gateway,Tags=[{Key=Name,Value=lab-igw}]'
aws ec2 attach-internet-gateway --internet-gateway-id igw-0d7a7e40e6fbe761e --vpc-id vpc-01ca1e18aa5fb468e
```
### VPC-01.5  Create the public route table and default route
Created a dedicated public route table with a `0.0.0.0/0` route pointing to the Internet Gateway while keeping the main route table isolated.
``` bash
aws ec2 create-route-table --vpc-id vpc-01ca1e18aa5fb468e
aws ec2 create-route --route-table-id rtb-09f24bab72b639a18 --destination-cidr-block 0.0.0.0/0 --gateway-id igw-0d7a7e40e6fbe761e
```
### VPC-01.6  Associate both public subnets with the public route table
 Associated both public-a and public-b with the public route table so instances inside them can route outbound traffic to the internet.
``` bash
aws ec2 associate-route-table --route-table-id rtb-09f24bab72b639a18 --subnet-id subnet-0f35c23248033e76e
aws ec2 associate-route-table --route-table-id rtb-09f24bab72b639a18 --subnet-id subnet-01b32c5568522e03b
```
### VPC-01.7  Turn on auto-assign public IPv4 for the public subnets
Enabled automatic public IPv4 assignment on the public subnets so launched instances receive a reachable public IP without manual configuration.
``` bash
aws ec2 modify-subnet-attribute --subnet-id subnet-0f35c23248033e76e --map-public-ip-on-launch
```

### Verify
``` bash
aws ec2 describe-route-tables --filters Name=vpc-id, Values=vpc-01ca1e18aa5fb468e shows 0.0.0.0/0 pointing to the IGW on the public route table only.
An instance launched in a public subnet (EC2-02) can reach the internet: curl -I https://aws.amazon.com.
```





