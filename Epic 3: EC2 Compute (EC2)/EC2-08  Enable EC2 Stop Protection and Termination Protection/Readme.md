# EC2-08 Enable EC2 Stop Protection and Termination Protection

Configured API-level stop and termination protections on an existing Amazon EC2 instance (i-0cba8ef3e13e64c80) using AWS CloudShell, verified enforcement via intentional failure tests, and confirmed attribute states.


### EC2-08.1: Enable Stop Protection

Summary: Enabled API stop protection on the EC2 instance so it cannot be stopped accidentally through the AWS Console, CLI, or SDKs.

``` bash
aws ec2 modify-instance-attribute \
  --instance-id i-0cba8ef3e13e64c80 \
  --disable-api-stop
```

* Description: Modifies the disableApiStop instance attribute to true, blocking standard stop requests while allowing reboots.


### EC2-08.2: Enable Termination Protection

Summary: Enabled API termination protection on the EC2 instance to prevent accidental permanent deletion.

``` bash
aws ec2 modify-instance-attribute \
  --instance-id i-0cba8ef3e13e64c80 \
  --disable-api-termination
```

* Description: Sets disableApiTermination to true at the AWS control-plane level so termination calls are rejected until explicitly unlocked.

### EC2-08.3: Prove Both Protections Work

Summary: Executed stop and terminate CLI calls against the protected instance to verify that AWS blocks both actions with an OperationNotPermitted error.

``` bash
aws ec2 stop-instances --instance-ids i-0cba8ef3e13e64c80
aws ec2 terminate-instances --instance-ids i-0cba8ef3e13e64c80
```

* Description: Confirms active enforcement by validating that both StopInstances and TerminateInstances API operations fail with OperationNotPermitted.


### EC2-08.4: Confirm the Attributes

Summary: Queried the instance metadata via AWS CLI to confirm that both protection flags are actively set to true.

``` bash
aws ec2 describe-instance-attribute \
  --instance-id i-0cba8ef3e13e64c80 \
  --attribute disableApiStop

aws ec2 describe-instance-attribute \
  --instance-id i-0cba8ef3e13e64c80 \
  --attribute disableApiTermination
```

* Description: Reads DisableApiStop and DisableApiTermination directly from EC2 instance attributes, returning "Value": true for both parameters.

### Best Practice: Configure OS-Level Shutdown Behavior

Summary: Updated instance-initiated shutdown behavior to stop so an OS-level shutdown command does not terminate the instance.

bash
aws ec2 modify-instance-attribute \
  --instance-id i-0cba8ef3e13e64c80 \
  --instance-initiated-shutdown-behavior stop


* Description: Ensures that running sudo shutdown -h now inside the guest OS stops the instance rather than triggering termination, complementing API-level protections.


  
* *Cleanup reminder:* Disable both protections (--no-disable-api-stop and --no-disable-api-termination) before attempting to terminate the instance in *EC2-12*.
