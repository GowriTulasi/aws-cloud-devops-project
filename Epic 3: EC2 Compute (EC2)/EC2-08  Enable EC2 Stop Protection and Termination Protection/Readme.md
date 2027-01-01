# EC2-08 Enable EC2 Stop Protection and Termination Protection

Protect an Amazon EC2 instance against accidental stops and terminations via the AWS Management Console, CLI, or API. This guide covers enabling both attributes, testing protection enforcement, and verifying the configuration.


### 1. Enable Stop Protection (EC2-08.1)

Enable API stop protection so the instance cannot be stopped accidentally:

``` bash
aws ec2 modify-instance-attribute \
  --instance-id i-0cba8ef3e13e64c80 \
  --disable-api-stop
```

### 2. Enable Termination Protection (EC2-08.2)

Enable API termination protection so the instance cannot be terminated accidentally:

``` bash
aws ec2 modify-instance-attribute \
  --instance-id i-0cba8ef3e13e64c80 \
  --disable-api-termination
```

### 3. Prove Both Protections Work (EC2-08.3)

Attempt to stop and terminate the instance to confirm both calls are blocked with an OperationNotPermitted error:

``` bash
aws ec2 stop-instances --instance-ids i-0cba8ef3e13e64c80
aws ec2 terminate-instances --instance-ids i-0cba8ef3e13e64c80
```

> *Expected Output:* Both commands fail with An error occurred (OperationNotPermitted).

### 4. Confirm the Attributes (EC2-08.4)

Verify that both DisableApiStop and DisableApiTermination are set to true:

``` bash
aws ec2 describe-instance-attribute \
  --instance-id i-0cba8ef3e13e64c80 \
  --attribute disableApiStop

aws ec2 describe-instance-attribute \
  --instance-id i-0cba8ef3e13e64c80 \
  --attribute disableApiTermination
```


## Best Practices

* *OS-level shutdowns:* Stop and termination protections only block AWS API and Console actions. Set the instance-initiated shutdown behavior to stop so an OS-level shutdown (sudo shutdown -h now) does not terminate the instance:
  bash
  aws ec2 modify-instance-attribute \
    --instance-id i-0cba8ef3e13e64c80 \
    --instance-initiated-shutdown-behavior stop
  
* *Cleanup reminder:* Disable both protections (--no-disable-api-stop and --no-disable-api-termination) before attempting to terminate the instance in *EC2-12*.
