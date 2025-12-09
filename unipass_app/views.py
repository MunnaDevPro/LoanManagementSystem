from django.shortcuts import render


def homepage(request):
    return render(request, "components/home/homepage.html")


def country_page(request):
    return render(request, "components/home/country/country_page.html")

def success_page(request):
    return render(request, "components/home/success/success_page.html")


def free_assessment(request):
    return render(request, "components/home/free_assessment/free_assessment.html")

def contact(request):
    return render(request, "components/home/contact/contact.html")

# def service(request):
#     return render(request, "components/home/service/service_page.html")