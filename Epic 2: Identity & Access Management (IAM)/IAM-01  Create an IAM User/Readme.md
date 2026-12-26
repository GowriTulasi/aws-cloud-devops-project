### IAM-01.1  Create the user
``` bash
aws iam create-user --user-name lab-user-01 --tags Key=Owner,Value=<your-name>
```
### IAM-01.2  Give console access with a forced password reset
Enables AWS Management Console login while forcing the user to set their own private password on first sign-in.
``` bash
aws iam create-login-profile --user-name lab-user-01 --password '<temporary-password>' --password-reset-required
```
### IAM-01.3  Have the user register an MFA device
Adds a second layer of authentication to protect the account against compromised credentials.
``` 
IAM console > Users > lab-user-01 > Security credentials > Assign MFA device.
```
### IAM-01.4  Create access keys only if CLI access is required
Store the keys in a password manager or secrets store, never in Git, and plan to rotate them.
aws iam create-access-key --user-name lab-user-01

### Verify
```
aws iam get-user --user-name lab-user-01 returns the user. The first console login forces a password change.
``` 

