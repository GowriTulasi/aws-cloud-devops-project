### IAM-02.1  Create the group
Creates an IAM group so permissions can be managed by role rather than assigned to individual users.
``` 
aws iam create-group --group-name ec2-readonly
```
### IAM-02.2  Add the user to the group
Assigns lab-user-01 to the ec2-readonly group so they inherit its permissions.
```
aws iam add-user-to-group --group-name ec2-readonly --user-name lab-user-01
```
### IAM-02.3  Confirm membership
Lists the group details and confirms lab-user-01 appears under the group's members.
```
aws iam get-group --group-name ec2-readonly
```
