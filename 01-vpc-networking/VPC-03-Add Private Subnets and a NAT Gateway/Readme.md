### VPC-03.1 Create two private subnets in different AZs
Provisioned two isolated private subnets (`10.0.11.0/24` and `10.0.12.0/24`) across separate Availability Zones without auto-assigned public IPs to host backend resources securely.
``` bash
aws ec2 create-subnet --vpc-id <vpc-id> --cidr-block 10.0.11.0/24 --availability-zone <region>a
aws ec2 create-subnet --vpc-id <vpc-id> --cidr-block 10.0.12.0/24 --availability-zone <region>b
```

### VPC-03.2 Allocate an Elastic IP for the NAT gateway
Reserved a static public IPv4 address within the VPC to serve as the outbound source IP for the NAT Gateway.
``` bash
aws ec2 allocate-address --domain vpc
```
### VPC-03.3 Create the NAT gateway in a public subnet and wait for it
Deployed a NAT Gateway inside an existing public subnet using the allocated Elastic IP and paused execution until the gateway reached the available state.
``` bash
aws ec2 create-nat-gateway --subnet-id <public-a-id> --allocation-id <eipalloc-id>
aws ec2 wait nat-gateway-available --nat-gateway-ids <nat-id>
```
### VPC-03.4 Create a private route table with a default route to the NAT gateway
Created a dedicated private route table and configured a default route (`0.0.0.0/0`) to forward all outbound internet traffic through the NAT Gateway.
``` bash
aws ec2 create-route-table --vpc-id <vpc-id>
aws ec2 create-route --route-table-id <private-rtb-id> --destination-cidr-block 0.0.0.0/0 --nat-gateway-id <nat-id>
```
### VPC-03.5 Associate both private subnets with the private route table
Linked both private subnets to the new private route table so instances inside them route outbound traffic through the NAT Gateway.
``` bash
aws ec2 associate-route-table --route-table-id <private-rtb-id> --subnet-id <private-a-id>
aws ec2 associate-route-table --route-table-id <private-rtb-id> --subnet-id <private-b-id>
```
### VPC-03.6 Test outbound access from a private instance
Connected to a private EC2 instance with no public IP via Session Manager (or a bastion host) and verified outbound internet connectivity using `curl`.
```
curl -I https://amazon.com
```
