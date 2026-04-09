from django.contrib import admin
from django.urls import path,include
from .views import shop_view,registration

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', shop_view, name='shopview'),
    path('registar/',registration,name='reg')
]