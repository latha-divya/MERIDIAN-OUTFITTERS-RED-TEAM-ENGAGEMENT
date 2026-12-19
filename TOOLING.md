# Project Tooling Information

## Python Environment
- Python version: 3.14.4 
- Pip version: 25.1.1

## Python Libraries
- requests: 2.34.2
- beautifulsoup4: 4.15.0
- pandas: 3.1.2
- matplotlib: 3.11.2

## Docker Information
- gophish/gophish:0.12.1
- hello-world:latest
- mailhog/mailhog:latest
- meridian-target:latest

## System Information
- Git version: 2.53.0
- Docker version: 29.1.3
- Docker Compose version: v5.8.1
- Python version: 3.14.4
- Pip version: 25.1.1
- curl version: 8.18.0
- dig version: 9.20.24
- ExifTool version: 13.50
- theHarvester version: 5.0.0
- Graphviz (dot) version: 14.1.2

## Day 2 - Docker Compose Implementation

### 1. Docker Images
- GoPhish: gophish/gophish:0.12.1
- MailHog: mailhog/mailhog:latest
- Meridian: meridian-target:latest

### 2. Docker Compose
- Configuration: infra/docker-compose.yml
- Compose version: 2.40.3
- Configuration validation: Successful
- Docker network: infra_default

### 3. MailHog
- SMTP: 127.0.0.1:1025
- Web interface: http://127.0.0.1:8025
- Connection status: Connected
- Inbox status: Empty (no test emails sent)

### 4. GoPhish
- Admin interface: https://127.0.0.1:3333
- Landing port mapping configured: 127.0.0.1:8080 -> container port 80
- Initial administrator login: Successful

### 5. Container Verification
- MailHog: Running
- GoPhish: Running
- Meridian: Running (health-check issue under investigation)
- Restart policy for Meridian: unless-stopped

### 6. Evidence
- day2-01-target-running.png
- day2-02-gophish-dashboard.png
- day2-03-mailhog-connected.png

