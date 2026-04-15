#!/bin/bash

# Django VPS Deployment Script
# Hevora.tech VPS Deployment

echo "🚀 Starting deployment for hevora.tech"

# Update system
sudo apt update && sudo apt upgrade -y

# Install required packages
sudo apt install -y python3 python3-pip python3-venv nginx curl software-properties-common

# Install Certbot for SSL
sudo apt install -y certbot python3-certbot-nginx

# Create project directory
sudo mkdir -p /var/www/landing_page
sudo chown $USER:$USER /var/www/landing_page

# Copy project files
echo "📁 Copying project files..."
cp -r * /var/www/landing_page/
cd /var/www/landing_page

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt
pip install gunicorn

# Collect static files
echo "🎨 Collecting static files..."
python manage.py collectstatic --noinput

# Database migrations
echo "🗄️ Running migrations..."
python manage.py migrate

# Create superuser (optional)
echo "👤 Creating superuser (optional)..."
python manage.py createsuperuser || true

# Update Nginx configuration
echo "🌐 Configuring Nginx..."
sudo cp nginx.conf /etc/nginx/sites-available/landing_page
sudo ln -sf /etc/nginx/sites-available/landing_page /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default

# Test Nginx configuration
sudo nginx -t

# Setup SSL with Let's Encrypt
echo "🔒 Setting up SSL..."
sudo certbot --nginx -d hevora.tech -d www.hevora.tech --non-interactive --agree-tos --email admin@hevora.tech

# Create systemd service for Gunicorn
echo "⚙️ Creating systemd service..."
sudo tee /etc/systemd/system/gunicorn.service > /dev/null <<EOF
[Unit]
Description=gunicorn daemon
After=network.target

[Service]
User=www-data
Group=www-data
WorkingDirectory=/var/www/landing_page
ExecStart=/var/www/landing_page/venv/bin/gunicorn --config gunicorn.conf.py landing_page.wsgi:application
Restart=always

[Install]
WantedBy=multi-user.target
EOF

# Enable and start services
echo "🔄 Starting services..."
sudo systemctl daemon-reload
sudo systemctl enable gunicorn
sudo systemctl start gunicorn
sudo systemctl enable nginx
sudo systemctl restart nginx

# Check service status
echo "📊 Checking service status..."
sudo systemctl status gunicorn --no-pager
sudo systemctl status nginx --no-pager

echo "✅ Deployment complete!"
echo "🌐 Your site is available at: https://hevora.tech"
echo "🔧 Admin panel: https://hevora.tech/admin"
echo "📝 Logs:"
echo "  Gunicorn: sudo journalctl -u gunicorn -f"
echo "  Nginx: sudo tail -f /var/log/nginx/error.log"
