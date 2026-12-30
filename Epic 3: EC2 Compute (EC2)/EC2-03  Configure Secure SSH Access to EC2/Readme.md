# EC2-03: Configure Secure SSH Access to EC2

## Summary
Configure secure SSH access to an AWS EC2 instance by restricting inbound port 22 traffic, disabling root and password-based authentication, and provisioning a dedicated administrative user with key-based access.

###  EC2-03.1 Restrict port 22 in the security group to your IP as /32
* *Description:* Limit SSH network exposure by updating the instance's Security Group rules to only allow inbound traffic on port 22 from your specific IPv4 address (/32 CIDR block).

### EC2-03.2 Disable password login and root login
* *Description:* Harden the SSH daemon configuration to prevent brute-force password attacks and direct root access. Edit /etc/ssh/sshd_config (or add a drop-in file under /etc/ssh/sshd_config.d/) with the following directives:
  ``` 
  PasswordAuthentication no
  PermitRootLogin no
  ```
  
 * *Note:* Keep your current SSH session open while testing these changes to avoid locking yourself out.

### EC2-03.3 Validate the configuration and reload sshd
* *Description:* Test the updated SSH configuration syntax for errors before safely reloading the SSH service to apply the new security rules.
  ``` bash
  sudo sshd -t && sudo systemctl reload sshd
  ```

###  EC2-03.4 Create a named admin user with their own key
* *Description:* Provision a dedicated non-root user with sudo privileges (wheel group) and configure their .ssh directory with strict permissions for key-based authentication.
 ``` bash
  sudo useradd -m -G wheel <admin-user>
  sudo install -d -m 700 -o <admin-user> -g <admin-user> /home/<admin-user>/.ssh
``` 
  ## put the public key in /home/<admin-user>/.ssh/authorized_keys with mode 600


## Verification Criteria
* Password login and root login are refused.
* Key-based login for the named <admin-user> works.
* sudo privileges work properly for that user.
