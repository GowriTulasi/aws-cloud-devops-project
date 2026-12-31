# EC2-06: Host an Application on EC2 with an Elastic IP

## Overview
Deployed a sample Python web application on an Amazon Linux EC2 instance under a dedicated non-root user (appuser), managed it with systemd, and configured Nginx as a reverse proxy on port 80 accessible via a static Elastic IP (34.227.0.207).

---

## Repository Files
* [app.py](./app.py) — Lightweight Python HTTP server listening on 127.0.0.1:8080.
* [sample-app.service](./sample-app.service) — systemd unit file to run the app automatically as appuser.
* [app.conf](./app.conf) — Nginx reverse proxy configuration forwarding port 80 to 127.0.0.1:8080.



### EC2-06.1: Deploy a Sample Application Listening on Localhost as a Systemd Service
*Summary:* Created a non-root system user (appuser), deployed app.py to /opt/sample-app listening on 127.0.0.1:8080, and configured sample-app.service to run automatically at boot.

``` bash
sudo useradd --system --no-create-home --shell /sbin/nologin appuser
sudo mkdir -p /opt/sample-app
```
# Place app.py in /opt/sample-app/app.py
``` bash
sudo chown -R appuser:appuser /opt/sample-app
```

# Place sample-app.service in /etc/systemd/system/sample-app.service
``` bash
sudo systemctl daemon-reload
sudo systemctl enable --now sample-app
```

* *Description:* Isolates application execution from root privileges using --system and /sbin/nologin, assigns directory ownership to appuser, and registers a systemd unit file so the Python HTTP server starts on boot and restarts automatically on failure.

### EC2-06.2: Configure Nginx as a Reverse Proxy to the App
*Summary:* Configured Nginx using app.conf in /etc/nginx/conf.d/ to forward incoming HTTP traffic on port 80 to the backend Python service on 127.0.0.1:8080.
## Place app.conf in /etc/nginx/conf.d/app.conf

``` bash
cat /etc/nginx/conf.d/app.conf
```
* *Description:* Uses proxy_pass along with Host and X-Real-IP headers so Nginx handles public port 80 traffic while keeping the application bound strictly to localhost (127.0.0.1:8080).


### EC2-06.3: Reload Nginx and Test Through the Elastic IP
*Summary:* Validated the Nginx configuration, reloaded the service, and verified end-to-end public HTTP access via the attached Elastic IP (34.227.0.207).

``` bash
sudo nginx -t && sudo systemctl reload nginx
curl http://34.227.0.207
```
* *Description:* Tests Nginx syntax (nginx -t), reloads the configuration without downtime, and sends an HTTP request to http://34.227.0.207 confirming the response Hello from Sample App behind Nginx on EC2!.



## Verification Criteria
* The app is reachable publicly through Nginx on port 80 (http://34.227.0.207).
* Port 8080 remains bound to 127.0.0.1 and is not exposed in the Security Group.
