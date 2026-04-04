from django.contrib import admin
from django.urls import path,include
from .views import shpo_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', shpo_view)
]