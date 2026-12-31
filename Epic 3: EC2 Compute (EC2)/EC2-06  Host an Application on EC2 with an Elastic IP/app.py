sudo useradd --system --no-create-home --shell /sbin/nologin appuser
sudo mkdir -p /opt/sample-app

sudo tee /opt/sample-app/app.py > /dev/null << 'EOF'
from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/plain")
        self.end_headers()
        self.wfile.write(b"Hello from Sample App behind Nginx on EC2!\n")

HTTPServer(("127.0.0.1", 8080), Handler).serve_forever()
EOF

sudo chown -R appuser:appuser /opt/sample-app

sudo tee /etc/systemd/system/sample-app.service > /dev/null << 'EOF'
[Unit]
Description=Sample Python Web Application
After=network.target

[Service]
User=appuser
Group=appuser
WorkingDirectory=/opt/sample-app
ExecStart=/usr/bin/python3 /opt/sample-app/app.py
Restart=always

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable --now sample-app
