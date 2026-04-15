# Django VPS Deployment Guide

## 🚀 Quick Deployment

### Prerequisites
- Ubuntu 20.04+ or Debian 10+
- Domain name pointed to VPS IP
- SSH access to VPS

### One-Command Deployment
```bash
# Clone and deploy
git clone <your-repo>
cd landing_page
chmod +x deploy.sh
./deploy.sh your_domain.com
```

## 📋 Manual Deployment Steps

### 1. Server Setup
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install packages
sudo apt install -y python3 python3-pip python3-venv nginx curl
```

### 2. Project Setup
```bash
# Create directory
sudo mkdir -p /var/www/landing_page
sudo chown $USER:$USER /var/www/landing_page

# Copy files
cp -r * /var/www/landing_page/
cd /var/www/landing_page

# Virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
pip install gunicorn
```

### 3. Django Setup
```bash
# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser
```

### 4. Nginx Configuration
```bash
# Copy and configure nginx
sudo sed -i 's/your_domain.com/your_actual_domain.com/g' nginx.conf
sudo cp nginx.conf /etc/nginx/sites-available/landing_page
sudo ln -sf /etc/nginx/sites-available/landing_page /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default

# Test and restart
sudo nginx -t
sudo systemctl restart nginx
```

### 5. SSL Certificate
```bash
# Install certbot
sudo apt install -y certbot python3-certbot-nginx

# Get SSL certificate
sudo certbot --nginx -d your_domain.com -d www.your_domain.com
```

### 6. Gunicorn Service
```bash
# Create systemd service
sudo systemctl daemon-reload
sudo systemctl enable gunicorn
sudo systemctl start gunicorn
```

## 🔧 Configuration Files

### nginx.conf
- SSL/TLS configuration
- Static file serving
- Gunicorn proxy
- Security headers
- Gzip compression

### gunicorn.conf.py
- Optimized worker settings
- Performance tuning
- Security limits

### production.py
- Production Django settings
- Security configurations
- Logging setup

## 📊 Service Management

### Check Service Status
```bash
# Gunicorn
sudo systemctl status gunicorn

# Nginx
sudo systemctl status nginx

# View logs
sudo journalctl -u gunicorn -f
sudo tail -f /var/log/nginx/error.log
```

### Restart Services
```bash
sudo systemctl restart gunicorn
sudo systemctl restart nginx
```

## 🔒 Security Features

- SSL/TLS with Let's Encrypt
- Security headers
- CSRF protection
- Secure cookies
- File upload restrictions
- Rate limiting ready

## 📈 Performance Optimizations

- Gzip compression
- Static file caching
- Gunicorn workers optimization
- Database connection pooling ready

## 🚨 Troubleshooting

### Common Issues
1. **502 Bad Gateway**: Gunicorn not running
2. **404 Not Found**: Nginx configuration issue
3. **SSL Error**: Certificate not installed

### Solutions
```bash
# Check Gunicorn
sudo systemctl status gunicorn
sudo journalctl -u gunicorn

# Check Nginx
sudo nginx -t
sudo systemctl status nginx

# Restart services
sudo systemctl restart gunicorn nginx
```

## 📞 Support

- Admin Panel: `https://your_domain.com/admin`
- Django Logs: `/var/www/landing_page/django.log`
- Nginx Logs: `/var/log/nginx/error.log`
