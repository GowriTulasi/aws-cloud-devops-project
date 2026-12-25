### 1. Launch NAT Instance (VPC-04.1)
- Launched an Amazon Linux 2023 t2.micro instance in the *Public Subnet* with a public IP assigned.
- Configured the Security Group to allow inbound traffic from the *Private Subnet CIDR* (10.0.x.0/24) and SSH access for setup.

### 2. Disable Source/Destination Check (VPC-04.2)
Disabled EC2's default source/destination check so the instance can forward traffic not directly addressed to its own IP:
``` bash
aws ec2 modify-instance-attribute --instance-id <nat-instance-id> --no-source-dest-check
```

### 3. Enable IP Forwarding & NAT Masquerading (VPC-04.3)
Connected to the NAT instance, enabled kernel IP forwarding, and configured iptables masquerading to translate private IPs to the NAT instance's public IP:
``` bash
ip -br addr
echo "net.ipv4.ip_forward = 1" | sudo tee /etc/sysctl.d/90-nat.conf
sudo sysctl --system
sudo dnf install -y iptables-services
sudo iptables -t nat -A POSTROUTING -o ens5 -s 10.0.0.0/16 -j MASQUERADE
sudo service iptables save
```

### 4. Update Private Route Table (VPC-04.4)
Replaced the default internet route (0.0.0.0/0) in the private route table to target the NAT instance:
```bash
aws ec2 replace-route --route-table-id <private-rtb-id> --destination-cidr-block 0.0.0.0/0 --instance-id <nat-instance-id>
```

### 5. Verification & Cleanup (VPC-04.5)
- Verified outbound internet connectivity from the private EC2 instance using curl -I https://aws.amazon.com.
- Restored the route table back to the NAT Gateway and terminated the NAT instance to clean up resources.
