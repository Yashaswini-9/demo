from django.contrib import admin
from django.urls import path, include   

urlpatterns = [
    path("",include('demoapp.urls')),  # Include the demoapp URLs
    path('admin/', admin.site.urls),
]
