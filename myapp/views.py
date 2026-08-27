from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("hi,there this is my app that am trying to make let's hope I end up better than this.")
