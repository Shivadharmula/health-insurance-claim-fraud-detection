"""
WSGI config for identifying_health_insurance_claim_frauds.
"""

import pymysql
pymysql.install_as_MySQLdb()   # ✅ Add this

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'identifying_health_insurance_claim_frauds.settings')

application = get_wsgi_application()
