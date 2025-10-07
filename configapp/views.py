from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.



def aboutapp(request):
    return HttpResponse("salom about funksiya")