from django.contrib import admin

from .models import TodoItem


# Register your models here.
@admin.register(TodoItem)
class TodoItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'completed', 'created_at', 'updated_at')
    search_fields = ('title', 'description')
    list_filter = ('completed', 'created_at')
