from django.shortcuts import render
from django.http import HttpResponse

def biriyani(request):
    return HttpResponse('Order biriyani')

def kabab(request):
    return HttpResponse('Order kabab')
