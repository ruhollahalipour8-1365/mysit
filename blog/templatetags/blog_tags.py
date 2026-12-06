from django import template
from blog.models import Post, Category 

register = template.Library()

@register.simple_tag
def function(a):
    return a+10

@register.simple_tag(name='hello')
def hello2():
    return 'hello'
@register.simple_tag(name='posts')
def funtion():
    posts = Post.objects.filter(status=1)
    return posts

@register.filter
def snippet(value,arg=40):   
    return value[:arg]  + "..."

@register.inclusion_tag('blog/blog-popular-post.html')
def latestposts(arg=3):
    posts = Post.objects.filter(status=1).order_by('-published_date')[:arg]
    return {'posts':posts} 

@register.inclusion_tag('blog/blog-post-category.html')
def postcategories():
    posts = Post.objects.filter(status=1)
    categories = Category.objects.all()  # حرف C بزرگ (نام کلاس)
    cat_dict = {}
    for name in categories:
        cat_dict[name] = posts.filter(category=name).count() # اینجا category با c کوچک (نام فیلد)
    return {'categories': cat_dict}

