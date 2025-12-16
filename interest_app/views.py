from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def interest_home(request):
    return HttpResponse("Welcome to the Interest App Home Page!")