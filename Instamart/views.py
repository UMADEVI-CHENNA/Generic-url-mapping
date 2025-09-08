from django.shortcuts import render
from django.http import HttpResponse

def chips(request):
    return HttpResponse('Order Chips')
def dairymilk(request):
    return HttpResponse('Order dairymilk')
