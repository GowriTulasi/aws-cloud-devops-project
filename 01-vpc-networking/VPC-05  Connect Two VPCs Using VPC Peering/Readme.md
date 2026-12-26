### VPC-05 connects two isolated VPCs (10.0.0.0/16 and 10.1.0.0/16) using an AWS VPC Peering connection so instances in both networks can communicate securely via private IP addresses without using the public internet. ###

 ### VPC-05.1  Create a second VPC with a non-overlapping CIDR ###
Peering is not possible between overlapping CIDRs.
``` bash
aws ec2 create-vpc --cidr-block 10.1.0.0/16 --tag-specifications 'ResourceType=vpc,Tags=[{Key=Name,Value=lab-vpc-b}]'
```
 ### VPC-05.2  Request and accept the peering connection ###
 ``` 
 aws ec2 create-vpc-peering-connection --vpc-id <vpc-a-id> --peer-vpc-id <vpc-b-id>
 aws ec2 accept-vpc-peering-connection --vpc-peering-connection-id <pcx-id>
 ``` 
 
### VPC-05.3  Add routes on both sides ###
Every route table that serves the subnets involved needs a route to the other VPC's CIDR.
 
 ``` bash
aws ec2 create-route --route-table-id <rtb-in-vpc-a> --destination-cidr-block 10.1.0.0/16 --vpc-peering-connection-id <pcx-id>
aws ec2 create-route --route-table-id <rtb-in-vpc-b> --destination-cidr-block 10.0.0.0/16 --vpc-peering-connection-id <pcx-id>
```

### VPC-05.4  Allow the peer CIDR in the security groups
Open only the ports you need, for example SSH or ICMP for testing.
```
aws ec2 authorize-security-group-ingress --group-id <sg-in-vpc-b> --protocol icmp --port -1 --cidr 10.0.0.0/16
 ```
### VPC-05.5  Test private-IP connectivity between instances in both VPCs ###
``` 
ping <private-ip-in-vpc-b>
```
### Verify ###
Traffic works by private IP in both directions. Removing a route breaks it (this proves the route is what makes it work).
