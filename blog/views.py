from django.shortcuts import render ,get_object_or_404
from blog.models import Post,Comment
from django.core.paginator import Paginator ,EmptyPage ,PageNotAnInteger
from blog.forms import CommentForm
from django.contrib import messages
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

# Create your views here.
from django.http import HttpRequest, HttpResponse,JsonResponse

@login_required
def blog_view(request, **kwargs):
    posts = Post.objects.filter(status=1)
    #print(kwargs)
    
    if kwargs.get('cat_name') is not None:
        posts = posts.filter(category__name=kwargs['cat_name'])
        
    if kwargs.get('author_username') is not None:
        posts = posts.filter(author__username=kwargs['author_username'])

    if kwargs.get('tag_name') is not None:
        posts = posts.filter(tags__name=kwargs['tag_name'])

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
 
def blog_single(request, pid) -> HttpResponse:
    post = get_object_or_404(Post, pk=pid, status=1)
    comments = Comment.objects.filter(post=post.id, approach=True).order_by('-created_date')
    
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)  # <--- ذخیره موقت
            comment.post = post                # <--- اتصال به پست فعلی
            comment.save()                     # <--- ذخیره نهایی
            messages.success(request, 'کامنت شما با موفقیت ثبت شد!')
            return redirect('blog:single', pid=post.id)  # <--- ریدایرکت
        else:
            messages.error(request, 'خطا در ثبت کامنت. لطفاً فرم را بررسی کنید.')
    else:
        form = CommentForm()
    
    context = {'post': post, 'comments': comments, 'form': form}
    return render(request, 'blog/blog-single.html', context)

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