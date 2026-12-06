from django.contrib import admin
from .models import Post, Category, Tag, Contact

class PostAdmin(admin.ModelAdmin):
    date_hierarchy = 'created_date'
    empty_value_display = '-empty-'
    list_display= ('title','author','counted_views','status','created_date','updated_date')
    list_filter = ('status','author',)
    #ordering = ['-created_date']
    search_fields = ['title','content']

admin.site.register(Post,PostAdmin)
admin.site.register(Category)
admin.site.register(Tag)
class contactAdmin(admin.ModelAdmin):
    list_display = ('name','email','created_date')
    search_fields = ('name','message')
    list_filter = ('email',)
    date_hierarchy = 'created_date'

admin.site.register(Contact,contactAdmin)