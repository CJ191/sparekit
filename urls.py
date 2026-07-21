"""
URL configuration for the sparekit project.
Delegates all app-level routes to the `inventory` app.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('inventory.urls')),
]
