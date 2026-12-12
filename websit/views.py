from django.shortcuts import render
from django.http import HttpRequest,JsonResponse,HttpResponseRedirect
from django.contrib import messages
from websit.models import Contact
from websit.forms import NameForm,ContactForm,NewsLetter
from django.shortcuts import redirect

from django.http import HttpRequest, HttpResponse,JsonResponse

def index_view(request: HttpRequest) -> HttpResponse:
    return render(request,'websit/index.html')

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)  # <--- C بزرگ
        if form.is_valid():
            form.save()
            messages.success(request, 'پیام شما با موفقیت ارسال شد!')
            return render(request, 'websit/contact.html', {'form': ContactForm(), 'success': True})
        else:
            messages.error(request, 'خطا در ارسال پیام. لطفاً فرم را بررسی کنید.')
            # اینجا هم میتوانید ریدایرکت کنید یا بگذارید صفحه رندر شود
    else:
        form = ContactForm()  # <--- C بزرگ
    
    return render(request, 'websit/contact.html', {'form': form})


def newsletter_view(request):
    if request.method == 'POST':
        form = NewsLetter(request.POST)
        if form.is_valid():
            form.save()
            messages.add_message(request,messages.SUCCESS, 'your ticket submited SUCCESSFULLY') # پیام موفقیت
            return HttpResponseRedirect('/')
    else:
        return HttpResponseRedirect('/')

def about_view(request: HttpRequest) -> HttpResponse:
    return render(request,'websit/about.html')

def test_view(request): 
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save() 
            messages.add_message(request,messages.SUCCESS, 'your ticket submited SUCCESSFULLY') # پیام موفقیت
        else:
             messages.add_message(request,messages.ERROR,'your ticket didnt SUCCESSFULLY') # پیام موفقیت
    form = ContactForm()
    return render(request,'test.html',{'form': form})
