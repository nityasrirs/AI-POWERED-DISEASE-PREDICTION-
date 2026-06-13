# Deployment Guide

This guide provides instructions for deploying the AI-Powered Multi-Disease Prediction System to various platforms.

## Table of Contents
1. [Local Development](#local-development)
2. [Production Deployment](#production-deployment)
3. [Cloud Platforms](#cloud-platforms)
4. [Docker Deployment](#docker-deployment)
5. [Security Considerations](#security-considerations)

## Local Development

### Prerequisites
- Python 3.8+
- pip package manager
- Virtual environment (recommended)

### Setup Steps

1. **Create Virtual Environment**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Train Models**
```bash
python train_all_models.py
```

4. **Run Application**
```bash
python app.py
```

5. **Access Application**
```
http://localhost:5000
```

## Production Deployment

### Configuration Changes

1. **Update Secret Key in app.py**
```python
app.secret_key = 'your-secure-random-secret-key-here'
```

Generate a secure key:
```python
import secrets
print(secrets.token_hex(32))
```

2. **Disable Debug Mode**
```python
app.run(debug=False, host='0.0.0.0', port=5000)
```

3. **Use Production Server (Gunicorn)**
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Cloud Platforms

### Heroku Deployment

1. **Create Procfile**
```
web: gunicorn app:app
```

2. **Create runtime.txt**
```
python-3.10.0
```

3. **Deploy**
```bash
heroku login
heroku create your-app-name
git push heroku main
```

### AWS EC2 Deployment

1. **Launch EC2 Instance** (Ubuntu 20.04)

2. **Connect and Install Dependencies**
```bash
sudo apt update
sudo apt install python3-pip python3-venv nginx
```

3. **Clone Project and Setup**
```bash
git clone your-repo-url
cd multi_disease_prediction
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python train_all_models.py
```

4. **Configure Nginx**
Create `/etc/nginx/sites-available/healthai`:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

5. **Enable Site**
```bash
sudo ln -s /etc/nginx/sites-available/healthai /etc/nginx/sites-enabled
sudo nginx -t
sudo systemctl restart nginx
```

6. **Run with Supervisor**
Install supervisor:
```bash
sudo apt install supervisor
```

Create `/etc/supervisor/conf.d/healthai.conf`:
```ini
[program:healthai]
directory=/path/to/multi_disease_prediction
command=/path/to/venv/bin/gunicorn -w 4 -b 127.0.0.1:5000 app:app
user=ubuntu
autostart=true
autorestart=true
stderr_logfile=/var/log/healthai/err.log
stdout_logfile=/var/log/healthai/out.log
```

Start service:
```bash
sudo supervisorctl reread
sudo supervisorctl update
sudo supervisorctl start healthai
```

### Google Cloud Platform (App Engine)

1. **Create app.yaml**
```yaml
runtime: python39

handlers:
- url: /static
  static_dir: static

- url: /.*
  script: auto
```

2. **Deploy**
```bash
gcloud app deploy
```

### Azure Web Apps

1. **Create Web App**
```bash
az webapp up --name your-app-name --resource-group your-rg --runtime "PYTHON:3.9"
```

2. **Configure Startup Command**
```
gunicorn --bind=0.0.0.0 --timeout 600 app:app
```

## Docker Deployment

### Create Dockerfile
```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Train models
RUN python train_all_models.py

EXPOSE 5000

CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "app:app"]
```

### Create docker-compose.yml
```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
    volumes:
      - ./database.db:/app/database.db
```

### Build and Run
```bash
docker-compose up --build -d
```

## Security Considerations

### 1. Environment Variables
Use environment variables for sensitive data:
```python
import os
app.secret_key = os.getenv('SECRET_KEY', 'default-dev-key')
```

### 2. HTTPS Configuration
Always use HTTPS in production. For Nginx:
```bash
sudo apt install certbot python3-certbot-nginx
sudo certbot --nginx -d your-domain.com
```

### 3. Database Security
- Use PostgreSQL or MySQL in production instead of SQLite
- Enable database backups
- Use connection pooling

### 4. Rate Limiting
Install Flask-Limiter:
```bash
pip install Flask-Limiter
```

Add to app.py:
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)
```

### 5. Input Validation
- Validate all user inputs
- Sanitize data before database operations
- Use parameterized queries (already implemented)

### 6. Firewall Configuration
```bash
sudo ufw allow 22
sudo ufw allow 80
sudo ufw allow 443
sudo ufw enable
```

## Monitoring and Logging

### Application Logging
```python
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(levelname)s: %(message)s',
    handlers=[
        logging.FileHandler('app.log'),
        logging.StreamHandler()
    ]
)
```

### Health Check Endpoint
Add to app.py:
```python
@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200
```

## Backup Strategy

### Database Backup
```bash
# Automated daily backup
0 2 * * * cp /path/to/database.db /backups/database_$(date +\%Y\%m\%d).db
```

### Model Backup
```bash
# Backup models directory
tar -czf models_backup.tar.gz models/
```

## Performance Optimization

1. **Enable Caching**
```bash
pip install Flask-Caching
```

2. **Use CDN for Static Files**
- Move static assets to CDN
- Update template URLs

3. **Database Optimization**
- Add indexes to frequently queried columns
- Use connection pooling

4. **Load Balancing**
- Use multiple Gunicorn workers
- Implement reverse proxy load balancing

## Troubleshooting

### Common Issues

**Port Already in Use**
```bash
# Find process
lsof -i :5000
# Kill process
kill -9 PID
```

**Database Locked**
- Ensure only one instance is running
- Check file permissions

**Models Not Loading**
- Verify models directory exists
- Re-train models if corrupted

## Support

For deployment issues:
- Check application logs
- Review nginx/apache error logs
- Verify firewall settings
- Test with health check endpoint

---

**Last Updated:** 2024  
**Version:** 1.0.0
