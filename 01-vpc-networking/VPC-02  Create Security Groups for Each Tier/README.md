# VPC-02 Create Security Groups for Each Tier

### VPC-02.1 Create a web tier security group

Created a dedicated web-tier security group (web-sg) inside lab-vpc to control inbound and outbound traffic for public-facing web instances.
```bash
aws ec2 create-security-group --group-name web-sg --description "Web tier" --vpc-id vpc-01ca1e18aa5fb468e
```
### VPC-02.2 Add web inbound rules

Allowed public HTTP (80) and HTTPS (443) web traffic while restricting SSH (22) access strictly to my own /32 IPv4 address for secure administration.
``` bash
aws ec2 authorize-security-group-ingress --group-id sg-07701c53a5227e012 --protocol tcp --port 80 --cidr 0.0.0.0/0
aws ec2 authorize-security-group-ingress --group-id sg-07701c53a5227e012 --protocol tcp --port 443 --cidr 0.0.0.0/0
aws ec2 authorize-security-group-ingress --group-id sg-07701c53a5227e012 --protocol tcp --port 22 --cidr <your-public-ip>/32
```

### VPC-02.3 Create a database-tier security group that trusts the web tier by group ID

Created a database-tier security group (db-sg) that permits MySQL traffic (port 3306) only from web-sg by security group ID rather than broad CIDR ranges.
``` bash
aws ec2 create-security-group --group-name db-sg --description "DB tier" --vpc-id vpc-01ca1e18aa5fb468e
aws ec2 authorize-security-group-ingress --group-id sg-0400545a1c6b72de9 --protocol tcp --port 3306 --source-group sg-07701c53a5227e012
```

### VPC-02.4 Review the final rules & Verification

Verified that SSH (port 22) is locked to a single /32 IP instead of 0.0.0.0/0 and that db-sg has zero CIDR-based inbound rules.
``` bash
aws ec2 describe-security-groups --group-ids sg-07701c53a5227e012 sg-0400545a1c6b72de9
```
