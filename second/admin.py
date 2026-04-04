from django.contrib import admin
from .models import Clothes,Size,Colors,Brend
# Register your models here.
admin.site.register(Clothes)
admin.site.register(Colors)
admin.site.register(Size)
admin.site.register(Brend)