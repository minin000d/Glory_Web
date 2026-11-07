from django.contrib import admin
from .models import Data, Number, Create, Time, Procedure, Accordion, Carousel, Avatar, Month

@admin.register(Create)
class CreateAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'month', 'data', 'number', 'time', 'procedure', 'phone', 'created']
    list_filter = ['first_name', 'last_name', 'created']

admin.site.register(Month)
admin.site.register(Number)
admin.site.register(Data)
admin.site.register(Time)
admin.site.register(Procedure)
admin.site.register(Accordion)
admin.site.register(Carousel)
admin.site.register(Avatar)
