from django.contrib import admin
from .models import Category, Application

# Register your models here.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    search_fields = ('name',)

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'status', 'created_at', 'user')
    search_fields = ('title', 'description')


