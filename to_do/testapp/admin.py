from webbrowser import register

from django.contrib import admin
from testapp.models import Todo
# Register your models here.
class TodoAdmin(admin.ModelAdmin):
    list_display = ('title','date','User')
admin.site.register(Todo,TodoAdmin)
