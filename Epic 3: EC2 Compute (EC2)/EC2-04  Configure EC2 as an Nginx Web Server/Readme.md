## EC2-04: Configure EC2 as an Nginx Web Server

### EC2-04.1: Install Nginx and start it at boot
*Summary:* Installed the Nginx web server package on the Amazon Linux 2023 EC2 instance and enabled the nginx systemd service so it starts immediately and automatically on system boot.

``` bash
sudo dnf install -y nginx
sudo systemctl enable --now nginx
```
* *Description:* Uses the dnf package manager to install nginx and configures systemd (enable --now) to launch the service immediately and persist across reboots.

### EC2-04.2: Deploy a test page that shows the hostname
*Summary:* Replaced the default Nginx index page with a custom HTML heading displaying the EC2 instance's internal hostname (ip-10-0-1-61.ec2.internal).

``` bash
echo "<h1>\$(hostname)</h1>" | sudo tee /usr/share/nginx/html/index.html
```
* *Description:* Evaluates the $(hostname) command and writes it inside an <h1> tag to /usr/share/nginx/html/index.html using sudo tee so incoming HTTP requests identify which instance served the page.


### EC2-04.3: Check the config and test locally and remotely
*Summary:* Validated the Nginx configuration syntax and verified that the web server returns HTTP/1.1 200 OK both locally via localhost and remotely via the instance's public IP (3.219.234.220).

``` bash
sudo nginx -t
curl -I http://localhost
curl -I http://3.219.234.220
```
* *Description:* Tests /etc/nginx/nginx.conf for syntax errors (nginx -t) and sends HEAD requests (curl -I) to verify local service availability and external HTTP port 80 connectivity.
