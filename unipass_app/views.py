from django.shortcuts import render, get_object_or_404
from unipass_app.models import StudyDestination, FAQItem, Country_page_hero_section
import json
from django.http import JsonResponse
from unipass_app.models import AssessmentSubmission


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
        StudyDestination.objects
        .select_related('hero_section') 
        .prefetch_related(
            'hero_images',                    
            'popular_universities',            
            'top_program_questions',  
        ),
        slug=slug
    )

    country_details = (
        Country_page_hero_section.objects.filter(destination=country).select_related('destination')
    )

    
    context = {
        'country': country,
        'country_details' : country_details,

        'hero_images': country.hero_images.all(),
        'why_choose_us_questions': country.why_choose_us_questions.all(),
        'top_program_questions': country.top_program_questions.all(),
        'popular_universities': country.popular_universities.all(),
    }

    return render(request, "components/home/country/country_page.html", context)




def country_page(request):
    return render(request, "components/home/country/country_page.html")

def success_page(request):
    return render(request, "components/home/success/success_page.html")





def submit_assessment(request):

    if request.method == "POST":

        data = request.POST


        submission = AssessmentSubmission(
            provider_first_name=data.get('provider_first_name'),
            provider_last_name=data.get('provider_last_name'),
            provider_title=data.get('provider_title'),
            provider_email=data.get('provider_email'),
            provider_phone=data.get('provider_phone'),
            provider_age=int(data.get('provider_age')),
            education_level=data.get('education_level'),
            cgpa=data.get('cgpa') if data.get('cgpa') else None, 
            preferred_country=data.get('preferred_country'),
            preferred_course=data.get('preferred_course') if data.get('preferred_course') else None,
            additional_info=data.get('additional_info') if data.get('additional_info') else None, 
        )
        submission.save()
        submission.full_clean()


        return JsonResponse({'success': True, 'message': 'Submission successful!'}, status=200)

    return render(request, "components/home/free_assessment/free_assessment.html")



def contact(request):
    return render(request, "components/home/contact/contact.html")

