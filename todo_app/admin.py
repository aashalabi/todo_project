from django.contrib import admin
from .models import Todo


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ('title', 'owner', 'due_date', 'resolved')
    list_filter = ('resolved', 'due_date')
    search_fields = ('title', 'description')