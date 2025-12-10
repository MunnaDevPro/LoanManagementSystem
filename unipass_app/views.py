from django.shortcuts import render, get_object_or_404
from unipass_app.models import StudyDestination, FAQItem, Country_page_hero_section, Country_page_hero_image

def homepage(request):
    destination = StudyDestination.objects.all()
    frequently_question = FAQItem.objects.all()[:5]
    context = {
        'destinations' : destination,
        'frequently_question':frequently_question
    }
    return render(request, "components/home/homepage.html", context)


def country_details(request, slug):
    country = get_object_or_404(
        StudyDestination.objects.select_related('hero_section')
        .prefetch_related('hero_images'),
        slug=slug
    )


    country_details = (
        Country_page_hero_section.objects.filter(destination=country)
    )
    print(country_details)
    
    context = {
        'country': country,
        'country_details' : country_details
    }

    return render(request, "components/home/country/country_page.html", context)




def country_page(request):
    return render(request, "components/home/country/country_page.html")

def success_page(request):
    return render(request, "components/home/success/success_page.html")


def free_assessment(request):
    return render(request, "components/home/free_assessment/free_assessment.html")

def contact(request):
    return render(request, "components/home/contact/contact.html")

