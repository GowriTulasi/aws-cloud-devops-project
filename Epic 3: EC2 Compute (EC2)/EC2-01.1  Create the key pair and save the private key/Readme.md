## EC2-01: Create an EC2 Key Pair

### EC2-01.1: Create the Key Pair and Save the Private Key
*Summary:* Generated an ed25519 EC2 key pair (lab-key) via the AWS CLI and saved the private key material locally to lab-key.pem.
``` bash
  aws ec2 create-key-pair --key-name lab-key --key-type ed25519 --query 'KeyMaterial' --output text > lab-key.pem
```   
* *Description:* Creates an asymmetric cryptographic key pair in AWS EC2 and outputs the raw private key directly into lab-key.pem so it can be used for secure SSH authentication.

### EC2-01.2: Restrict the Key File Permissions
*Summary:* Restricted local file permissions on lab-key.pem to read-only for the file owner (400) to satisfy SSH security requirements.
``` bash
  chmod 400 lab-key.pem
```  
* *Description:* Removes read, write, and execute permissions for group and public users (-r--------), preventing unauthorized local access and ensuring the SSH client accepts the private key file.

### EC2-01.3: Confirm the Key Pair Exists in AWS
*Summary:* Verified that lab-key is registered in AWS EC2 metadata without exposing the private key material.
``` bash
  aws ec2 describe-key-pairs --key-names lab-key
```   
* *Description:* Queries EC2 key pair metadata to confirm the key name, key pair ID, fingerprint, and ed25519 key type are active in the target region.

![EC2-01 Key Pair Verification](screenshots/ec2-01-key-pair.png)

> *Security Best Practice:* AWS does not retain a copy of the private key. lab-key.pem is stored securely in a local/CloudShell environment and excluded from this Git repository (via .gitignore).
