from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def home(request):
    return HttpResponse('HELLO WORLD of shopping')
def products(response):
    return HttpResponse('SHOP ABOUT PAGE=About499')
