from django.shortcuts import render


def homepage(request):
    return render(request, "components/home/homepage.html")


def country_page(request):
    return render(request, "components/home/country/country_page.html")