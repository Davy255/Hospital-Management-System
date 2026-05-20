# 🚀 Deployment Guide

Comprehensive guide for deploying the Hospital Management System to production environments.

## Table of Contents
- [Pre-Deployment Checklist](#pre-deployment-checklist)
- [Production Architecture](#production-architecture)
- [Backend Deployment](#backend-deployment)
- [Frontend Deployment](#frontend-deployment)
- [Database Setup](#database-setup)
- [SSL/TLS Configuration](#ssltls-configuration)
- [Monitoring & Logging](#monitoring--logging)
- [Backup & Recovery](#backup--recovery)
- [Scaling](#scaling)
- [Troubleshooting](#troubleshooting)

## Pre-Deployment Checklist

### Security
- [ ] Change `JWT_SECRET_KEY` to strong random value
- [ ] Set `FLASK_DEBUG=0`
- [ ] Enable HTTPS/SSL certificates
- [ ] Configure CORS for production domain only
- [ ] Update database credentials
- [ ] Set secure cookie flags
- [ ] Enable CSRF protection
- [ ] Review all API endpoints for security

### Performance
- [ ] Enable response compression
- [ ] Configure database connection pooling
- [ ] Set up caching (Redis)
- [ ] Optimize database indexes
- [ ] Configure CDN for static assets
- [ ] Set up monitoring and alerts

### Infrastructure
- [ ] Set up domain name
- [ ] Configure DNS records
- [ ] Provision SSL certificate
- [ ] Set up load balancer
- [ ] Configure firewall rules
- [ ] Plan backup strategy
- [ ] Set up logging system

### Testing
- [ ] Run full test suite
- [ ] Perform load testing
- [ ] Test all API endpoints
- [ ] Test all role-based features
- [ ] Test error handling
- [ ] Verify CORS settings

### Documentation
- [ ] Update environment variables
- [ ] Document deployment process
- [ ] Create runbooks
- [ ] Document recovery procedures
- [ ] Update API documentation

## Production Architecture

### Recommended Setup

```
┌─────────────────────────────────────┐
│    Cloudflare / CDN                 │
│    (Static assets, caching)         │
└───────────────┬─────────────────────┘
                │ HTTPS
                ↓
┌─────────────────────────────────────┐
│    Nginx / Load Balancer            │
│    (Port 443, SSL termination)      │
└───────────────┬─────────────────────┘
                │ HTTP
          ┌─────┴─────┐
          ↓           ↓
    ┌──────────┐  ┌──────────┐
    │Gunicorn  │  │Gunicorn  │
    │Instance 1│  │Instance 2│
    └────┬─────┘  └────┬─────┘
         └─────┬──────┘
              ↓
       ┌─────────────┐
       │ PostgreSQL  │
       │ (Primary)   │
       └──────┬──────┘
              │
              ↓
       ┌─────────────┐
       │ PostgreSQL  │
       │ (Replica)   │
       └─────────────┘
```

## Backend Deployment

### Using Gunicorn

#### Installation

```bash
# Install Gunicorn
pip install gunicorn

# Verify installation
gunicorn --version
```

#### Configuration

Create `gunicorn_config.py`:

```python
import os
import multiprocessing

# Server socket
bind = "0.0.0.0:5000"
backlog = 2048

# Worker processes
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = "sync"
worker_connections = 1000
timeout = 30
keepalive = 2

# Logging
accesslog = "/var/log/gunicorn/access.log"
errorlog = "/var/log/gunicorn/error.log"
loglevel = "info"

# Process naming
proc_name = "hospital_ms"

# Server mechanics
daemon = False
pidfile = "/var/run/gunicorn.pid"
umask = 0
user = "www-data"
group = "www-data"
tmp_upload_dir = None

# SSL (if not using reverse proxy)
keyfile = "/etc/ssl/private/hospital_ms.key"
certfile = "/etc/ssl/certs/hospital_ms.crt"

# Settings
preload_app = True
```

#### Run Gunicorn

```bash
# Simple start
gunicorn run:app

# With configuration file
gunicorn -c gunicorn_config.py run:app

# With environment variables
FLASK_ENV=production \
JWT_SECRET_KEY=your-secret-key \
DATABASE_URL=postgresql://user:pass@localhost/hospital_ms \
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

### Using systemd Service

Create `/etc/systemd/system/hospital-ms.service`:

```ini
[Unit]
Description=Hospital Management System
After=network.target

[Service]
Type=notify
User=www-data
Group=www-data
WorkingDirectory=/var/www/hospital-ms
Environment="PATH=/var/www/hospital-ms/.venv/bin"
Environment="FLASK_ENV=production"
Environment="DATABASE_URL=postgresql://user:pass@localhost/hospital_ms"
ExecStart=/var/www/hospital-ms/.venv/bin/gunicorn -w 4 -b 127.0.0.1:5000 run:app
ExecReload=/bin/kill -s HUP $MAINPID
KillMode=mixed
KillSignal=SIGTERM
Restart=on-failure
RestartSec=10s

[Install]
WantedBy=multi-user.target
```

Enable and start:

```bash
sudo systemctl enable hospital-ms
sudo systemctl start hospital-ms
sudo systemctl status hospital-ms
```

### Docker Deployment

Create `Dockerfile`:

```dockerfile
# Build stage
FROM python:3.10-slim as builder

WORKDIR /app

# Install dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Runtime stage
FROM python:3.10-slim

WORKDIR /app

# Install runtime dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy Python dependencies from builder
COPY --from=builder /root/.local /root/.local

# Set PATH
ENV PATH=/root/.local/bin:$PATH

# Copy application
COPY . .

# Create non-root user
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/api/health').read()"

# Expose port
EXPOSE 5000

# Run Gunicorn
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "--timeout", "60", "run:app"]
```

Build and run:

```bash
# Build image
docker build -t hospital-ms-backend:latest .

# Run container
docker run -d \
  --name hospital-ms \
  -p 5000:5000 \
  -e FLASK_ENV=production \
  -e DATABASE_URL=postgresql://user:pass@db:5432/hospital_ms \
  -e JWT_SECRET_KEY=your-secret-key \
  -v /var/lib/hospital-ms/logs:/app/logs \
  hospital-ms-backend:latest

# View logs
docker logs -f hospital-ms
```

### Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  backend:
    build: .
    container_name: hospital-ms-backend
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
      - DATABASE_URL=postgresql://hospital:password@db:5432/hospital_ms
      - JWT_SECRET_KEY=${JWT_SECRET_KEY}
    depends_on:
      - db
    volumes:
      - ./logs:/app/logs
    restart: unless-stopped
    networks:
      - hospital-network

  db:
    image: postgres:15-alpine
    container_name: hospital-ms-db
    environment:
      - POSTGRES_DB=hospital_ms
      - POSTGRES_USER=hospital
      - POSTGRES_PASSWORD=${DB_PASSWORD}
    volumes:
      - postgres-data:/var/lib/postgresql/data
    restart: unless-stopped
    networks:
      - hospital-network

  nginx:
    image: nginx:alpine
    container_name: hospital-ms-nginx
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx.conf:/etc/nginx/nginx.conf:ro
      - ./frontend/dist:/usr/share/nginx/html:ro
      - /etc/letsencrypt:/etc/letsencrypt:ro
    depends_on:
      - backend
    restart: unless-stopped
    networks:
      - hospital-network

volumes:
  postgres-data:

networks:
  hospital-network:
    driver: bridge
```

Start services:

```bash
# Set environment variables
export JWT_SECRET_KEY=your-secret-key
export DB_PASSWORD=your-db-password

# Start all services
docker-compose up -d

# View logs
docker-compose logs -f backend
```

## Frontend Deployment

### Static Hosting (Netlify, Vercel)

#### Build for Production

```bash
cd frontend
npm run build
```

This creates optimized `dist/` folder.

#### Deploy to Netlify

```bash
# Install Netlify CLI
npm install -g netlify-cli

# Deploy
netlify deploy --prod --dir=dist
```

#### Deploy to Vercel

```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
vercel --prod
```

### Nginx Configuration

Create `nginx.conf`:

```nginx
upstream api {
    server backend:5000;
}

server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    # Redirect to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;

    # SSL certificates
    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    # SSL configuration
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;

    # Security headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-XSS-Protection "1; mode=block" always;

    # Logging
    access_log /var/log/nginx/hospital_ms_access.log;
    error_log /var/log/nginx/hospital_ms_error.log;

    # Frontend
    location / {
        root /usr/share/nginx/html;
        index index.html;
        try_files $uri $uri/ /index.html;
    }

    # API proxy
    location /api/ {
        proxy_pass http://api/api/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }

    # Cache static assets
    location ~* \.(js|css|png|jpg|jpeg|gif|ico|svg|woff|woff2|ttf|eot)$ {
        expires 1y;
        add_header Cache-Control "public, immutable";
    }
}
```

## Database Setup

### PostgreSQL Production Setup

```bash
# Create database
sudo -u postgres createdb hospital_ms

# Create user
sudo -u postgres createuser hospital_ms
sudo -u postgres psql -c "ALTER USER hospital_ms PASSWORD 'strong_password';"

# Grant privileges
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE hospital_ms TO hospital_ms;"

# Run migrations
export DATABASE_URL=postgresql://hospital_ms:strong_password@localhost/hospital_ms
python -m flask db upgrade
```

### Backup Strategy

```bash
# Daily backup script
# /usr/local/bin/backup_hospital_ms.sh
#!/bin/bash

BACKUP_DIR="/var/backups/hospital_ms"
DATE=$(date +%Y%m%d_%H%M%S)

# Database backup
pg_dump hospital_ms > "$BACKUP_DIR/db_$DATE.sql"

# Compress
gzip "$BACKUP_DIR/db_$DATE.sql"

# Keep only last 7 days
find $BACKUP_DIR -name "db_*.sql.gz" -mtime +7 -delete

# Upload to S3 (optional)
aws s3 cp "$BACKUP_DIR/db_$DATE.sql.gz" s3://hospital-ms-backups/
```

### Restore from Backup

```bash
# Drop and recreate database
psql -U postgres -c "DROP DATABASE hospital_ms;"
psql -U postgres -c "CREATE DATABASE hospital_ms;"

# Restore backup
gunzip -c /var/backups/hospital_ms/db_20260520_120000.sql.gz | psql hospital_ms
```

## SSL/TLS Configuration

### Let's Encrypt (Free SSL)

```bash
# Install Certbot
sudo apt-get install certbot python3-certbot-nginx

# Get certificate
sudo certbot certonly --nginx -d yourdomain.com -d www.yourdomain.com

# Auto-renewal (runs daily)
sudo certbot renew --quiet
```

## Monitoring & Logging

### Application Monitoring

Use tools like:
- **Prometheus** - Metrics collection
- **Grafana** - Visualization
- **New Relic** - APM
- **DataDog** - Infrastructure monitoring

### Logging

```bash
# View Flask logs
tail -f /var/log/hospital-ms/error.log
tail -f /var/log/hospital-ms/access.log

# Centralized logging with ELK Stack
# Elasticsearch, Logstash, Kibana
```

### Health Checks

```bash
# API health check
curl http://localhost:5000/api/health

# Database connectivity
psql -U hospital_ms -d hospital_ms -c "SELECT 1"

# Frontend availability
curl -I https://yourdomain.com
```

## Backup & Recovery

### Automated Backups

```bash
# Add to crontab
0 2 * * * /usr/local/bin/backup_hospital_ms.sh
```

### Recovery Procedure

1. Stop application
2. Restore database
3. Restore file uploads (if applicable)
4. Verify data integrity
5. Restart application
6. Verify functionality

## Scaling

### Horizontal Scaling

```bash
# Multiple backend instances
docker-compose -f docker-compose.yml -f docker-compose.scale.yml up -d

# Load balancing with Nginx
upstream backend {
    server backend_1:5000;
    server backend_2:5000;
    server backend_3:5000;
}
```

### Database Optimization

```bash
# Connection pooling with PgBouncer
# Enable read replicas for reporting queries
# Implement caching layer with Redis
```

## Troubleshooting

### Application Won't Start

```bash
# Check logs
docker logs hospital-ms

# Check environment variables
env | grep FLASK

# Verify database connection
psql -U hospital_ms -d hospital_ms -c "SELECT 1"
```

### High CPU Usage

```bash
# Check process
top -p $(pgrep -f gunicorn)

# Increase workers if needed
# Reduce database queries
# Implement caching
```

### Database Connection Issues

```bash
# Check PostgreSQL status
sudo systemctl status postgresql

# Check connections
psql -l

# Kill idle connections if needed
```

### SSL Certificate Issues

```bash
# Check certificate expiry
openssl x509 -in /etc/letsencrypt/live/yourdomain.com/cert.pem -noout -dates

# Renew manually
sudo certbot renew --force-renewal
```

---

**Ready for production! 🚀**

Last Updated: May 2026
