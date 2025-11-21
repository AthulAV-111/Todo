from django.contrib import admin

# Register your models here.

from dolist.models import TodoList

admin.site.register(TodoList)

