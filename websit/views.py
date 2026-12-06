from django.shortcuts import render
from django.http import HttpRequest,JsonResponse

from django.http import HttpRequest, HttpResponse,JsonResponse

def index_view(request: HttpRequest) -> HttpResponse:
    return render(request,'websit/index.html')

def contact_view(request: HttpRequest) -> HttpResponse:
    return render(request,'websit/contact.html')

def about_view(request: HttpRequest) -> HttpResponse:
    return render(request,'websit/about.html')

def test_view(request): 
    if request.method == 'POST':
        name = request.POST.get('name')
        emali = request.POST.get('emali')
        suject = request.POST.get('suject')
        message = request.POST.get('message') 
        print(name,emali,suject,message)
    return render(request,'test.html',{})
