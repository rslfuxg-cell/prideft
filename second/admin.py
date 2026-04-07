from django.contrib import admin
from django.utils.html import mark_safe
from .models import Clothes
from .models import Clothes,Size,Colors,Brend

admin.site.register(Colors)
admin.site.register(Size)
admin.site.register(Brend)
class ClothesAdmin(admin.ModelAdmin):
    list_display = ('id', 'brand', 'image_tag')  # добавляем сюда

    def image_tag(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" width="50" height="50" />')
        return "Нет фото"

    image_tag.short_description = 'Фото'

admin.site.register(Clothes, ClothesAdmin)