from django.contrib import admin
from .models import Post, Category, Tag, Contact,Comment  
from django_summernote.admin import SummernoteModelAdmin


class PostAdmin(SummernoteModelAdmin):
    date_hierarchy = 'created_date'
    empty_value_display = '-empty-'
    list_display= ('title','author','counted_views','status','created_date','updated_date')
    list_filter = ('status','author',)
    #ordering = ['-created_date']
    search_fields = ['title','content']
    summernote_fields = ('content',)


class contactAdmin(admin.ModelAdmin):
    list_display = ('name','email','created_date')
    search_fields = ('name','message')
    list_filter = ('email',)
    date_hierarchy = 'created_date'
class CommentAdmin(admin.ModelAdmin):
    list_display = ('post','name', 'email', 'subject', 'approach', 'created_date')
    list_filter = ('approach', 'created_date')
    search_fields = ('name', 'post')

admin.site.register(Contact,contactAdmin)
admin.site.register(Post,PostAdmin)
admin.site.register(Category)
admin.site.register(Tag)
admin.site.register(Comment, CommentAdmin)

