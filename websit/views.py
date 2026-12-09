from django.shortcuts import render
from django.http import HttpRequest,JsonResponse,HttpResponseRedirect
from websit.models import Contact
from websit.forms import NameForm,contactform,NewsLetter

from django.http import HttpRequest, HttpResponse,JsonResponse

def index_view(request: HttpRequest) -> HttpResponse:
    return render(request,'websit/index.html')

def contact_view(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        form = contactform(request.POST)
        if form.is_valid():
            form.save()
    form = contactform()
    return render(request,'websit/contact.html',{'form':form })

def newsletter_view(request):
    if request.method == 'POST':
        form = NewsLetter(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect('/')
    else:
        return HttpResponseRedirect('/')



def about_view(request: HttpRequest) -> HttpResponse:
    return render(request,'websit/about.html')

def test_view(request): 
    if request.method == 'POST':
        form = contactform(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponse('Contact Saved Successfully!')
        else:
            return HttpResponse('not valid')
    form = contactform()
    return render(request,'test.html',{'form': form})
