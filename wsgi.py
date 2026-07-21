"""
WSGI config for the sparekit project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sparekit.settings')

application = get_wsgi_application()
