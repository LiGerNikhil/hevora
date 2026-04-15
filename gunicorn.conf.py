#!/usr/bin/env python
import multiprocessing

# Gunicorn configuration
bind = "127.0.0.1:8000"
workers = multiprocessing.cpu_count() * 2 + 1
worker_class = "sync"
worker_connections = 1000
max_requests = 1000
max_requests_jitter = 50
timeout = 30
keepalive = 2
preload_app = True
daemon = False
user = None
group = None
tmp_upload_dir = None
errorlog = "-"
accesslog = "-"
loglevel = "info"

# Security settings
limit_request_line = 4094
limit_request_fields = 100
limit_request_field_size = 8190
