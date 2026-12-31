# EC2-07: Change an EC2 Instance Type

## Description
Resize an existing Amazon EC2 instance by modifying its instance type (vertical scaling) to adjust compute, memory, or network capacity. Because changing the instance type requires stopping the instance, this guide includes compatibility checks, backup steps, and post-change verification.

## Prerequisites
- Completion of **EC2-02** (an existing running or stopped EC2 instance)
- AWS CLI configured with permissions for `ec2:StopInstances`, `ec2:ModifyInstanceAttribute`, `ec2:StartInstances`, and `ec2:DescribeInstances`
- A recent backup (AMI from **EC2-10** or EBS snapshot from **EBS-03**)


## Step-by-Step Instructions

### 1. Check Target Instance Type Compatibility (`EC2-07.1`)
Before resizing, confirm that your target instance type (e.g., `t3.small`) is compatible with your current instance:
- **CPU Architecture:** Must match your current AMI (`x86_64` or `arm64`).
- **Drivers:** Target Nitro-based instance types require Elastic Network Adapter (ENA) and NVMe drivers installed on the OS.
- **Virtualization:** Must use HVM virtualization.
  
``` bash
aws ec2 describe-instances \
  --instance-ids <instance-id> \
  --query "Reservations[].Instances[].[InstanceType,Architecture]" \
  --output table
```

### 2. Create a Backup (`EC2-07.2`)
Take a backup before modifying hardware attributes so you can roll back if boot issues occur:
- Create an Amazon Machine Image (**EC2-10**), or
- Create a snapshot of the attached EBS root volume (**EBS-03**).
``` bash 
ws ec2 create-image \
  --instance-ids <instance-id>\
  --name "lab-web-01-backup-before-resize" \
  --no-reboot
```

### 3. Stop the Instance (`EC2-07.3`)
An instance must be in the `stopped` state before its type can be modified.

```bash
aws ec2 stop-instances --instance-ids <instance-id>
aws ec2 wait instance-stopped --instance-ids <instance-id>
```

### 4. Modify the Instance Type and Restart (`EC2-07.4`)

Update the instance attribute to the new size and start the instance back up:
``` bash
aws ec2 modify-instance-attribute \
  --instance-id <instance-id> \
  --instance-type "{\"Value\": \"t3.small\"}"

aws ec2 start-instances --instance-ids <instance-id>
aws ec2 wait instance-running --instance-ids <instance-id>
```

## Verification
Run the following command to confirm the new instance type is active:

```bash
aws ec2 describe-instances \
  --instance-ids <instance-id> \
  --query 'Reservations[].Instances[].InstanceType' \
  --output text
```

- **Expected Output:** `t3.small`
- **Application Check:** Reconnect to the instance and verify that hosted services/applications start properly.
