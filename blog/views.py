from django.shortcuts import render ,get_object_or_404
from blog.models import Post
from django.core.paginator import Paginator ,EmptyPage ,PageNotAnInteger

# Create your views here.
from django.http import HttpRequest, HttpResponse,JsonResponse

def blog_view(request, **kwargs):
    posts = Post.objects.filter(status=1)
    #print(kwargs)
    
    if kwargs.get('cat_name') is not None:
        posts = posts.filter(category__name=kwargs['cat_name'])
        
    if kwargs.get('author_username') is not None:
        posts = posts.filter(author__username=kwargs['author_username'])

    posts = Paginator(posts,3)
    try:
        page_number = request.GET.get('page')
        posts = posts.get_page(page_number)
    except PageNotAnInteger:
        posts = posts.get_page(1)
    except EmptyPage:
        posts = posts.get_page(1)
    context = {'posts': posts}
    return render(request, 'blog/blog-home.html', context)
 
def blog_single(request,pid) -> HttpResponse:
    posts =Post.objects.filter(status= 1)
    post = get_object_or_404(Post,pk=pid,status=1)
    context = {'post':post}
    return render(request,'blog/blog-single.html',context)

def test(request):   
    context = {'name': 'test'}
    return render(request, 'test.html', context)

def blog_search(request):
    #print(request.__dict__)
    posts =Post.objects.filter(status= 1)
    if request.method == 'GET':
       # print(request.GET.get('s'))
       if s :=request.GET.get('s'):
         posts = posts.filter(content__contains=s)
    context = {'posts':posts}
    return render(request,'blog/blog-home.html',context)



def blog_category(request,cat_name):
    posts = Post.objects.filter(status=1)
    posts = posts.filter(category__name=cat_name)
    context = {'posts':posts}
    return render(request,'blog/blog-home.html',context)