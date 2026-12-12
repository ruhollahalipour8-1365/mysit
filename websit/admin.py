from django.contrib import admin
from .models import Contact,NewsLetter

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'is_read', 'created_date')
    list_filter = ('is_read', 'created_date')
    search_fields = ('name', 'email', 'subject', 'message')

@admin.register(NewsLetter)
class NewsLetterAdmin(admin.ModelAdmin):
    list_display = ('email', 'created_date')  # <--- این خط را اضافه کنید
    search_fields = ('email',) 
# Register your models here.
