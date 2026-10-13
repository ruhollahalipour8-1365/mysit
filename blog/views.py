from django.shortcuts import render

# Create your views here.
from django.http import HttpRequest, HttpResponse,JsonResponse

def blog_view(request: HttpRequest) -> HttpResponse:
    return render(request,'blog/blog-home.html')
 
def blog_single(request: HttpRequest) -> HttpResponse:
    return render(request,'blog-single.html')