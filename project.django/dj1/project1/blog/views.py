from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    return HttpResponse('BLOG HOME PAGE WELCOME')
def about(response):
    return HttpResponse('BLOG ABOUT-PAGE=About499')
