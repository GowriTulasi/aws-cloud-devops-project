### 1. Create Second VPC with Non-Overlapping CIDR (VPC-05.1)
``` bash
aws ec2 create-vpc \
  --cidr-block 10.1.0.0/16 \
  --tag-specifications 'ResourceType=vpc,Tags=[{Key=Name,Value=lab-vpc-b}]'
```

### 2. Request and Accept VPC Peering Connection (VPC-05.2)

# Request peering from VPC A to VPC B
``` aws ec2 create-vpc-peering-connection \
  --vpc-id <vpc-a-id> \
  --peer-vpc-id <vpc-b-id>
```
# Accept the peering request
``` 
aws ec2 accept-vpc-peering-connection \
  --vpc-peering-connection-id <pcx-id>
```

### 3. Update Route Tables on Both Sides (VPC-05.3)

# Route from VPC A to VPC B
``` 
aws ec2 create-route \
  --route-table-id <rtb-in-vpc-a> \
  --destination-cidr-block 10.1.0.0/16 \
  --vpc-peering-connection-id <pcx-id>
```
# Route from VPC B to VPC A
```
aws ec2 create-route \
  --route-table-id <rtb-in-vpc-b> \
  --destination-cidr-block 10.0.0.0/16 \
  --vpc-peering-connection-id <pcx-id>
```

### 4. Allow Peer CIDR Traffic in Security Group (VPC-05.4)
``` bash
aws ec2 authorize-security-group-ingress \
  --group-id <sg-in-vpc-b> \
  --protocol icmp \
  --port -1 \
  --cidr 10.0.0.0/16
```

### 5. Verify Private Connectivity (VPC-05.5)
From an EC2 instance inside lab-vpc, ping the private IPv4 address of an EC2 instance inside lab-vpc-b:
``` bash
ping <private-ip-in-vpc-b>
``` 
