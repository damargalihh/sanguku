"""
WSGI Configuration for PythonAnywhere
Copy isi file ini ke WSGI configuration file di PythonAnywhere
Path: /var/www/damargalihh_pythonanywhere_com_wsgi.py
"""

import os
import sys

# ========================================
# KONFIGURASI PATH - SESUAIKAN USERNAME
# ========================================
project_path = '/home/damargalihh/sanguku'
venv_path = '/home/damargalihh/sanguku/venv'

# Add project to sys.path
if project_path not in sys.path:
    sys.path.insert(0, project_path)

# Set Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'sanguku.settings'

# Activate virtual environment
activate_this = os.path.join(venv_path, 'bin', 'activate_this.py')
with open(activate_this) as file_:
    exec(file_.read(), dict(__file__=activate_this))

# Import Django application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
