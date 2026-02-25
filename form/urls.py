from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('core.urls')),           # Pour les membres
    path('api/auth/', include('authentication.urls')), # Pour login/logout
]