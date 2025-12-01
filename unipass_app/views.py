from django.shortcuts import render


def homepage(request):
    return render(request, "components/home/homepage.html")