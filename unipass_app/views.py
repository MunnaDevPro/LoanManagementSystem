from django.shortcuts import render, get_object_or_404
from unipass_app.models import StudyDestination, FAQItem, Country_page_hero_section
import json
from django.http import JsonResponse
from unipass_app.models import AssessmentSubmission,ConsultationRequest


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

        provider_age_str = data.get('provider_age')
        provider_age = int(provider_age_str) if provider_age_str and provider_age_str.isdigit() else None
        
        cgpa_val = data.get('cgpa', None)
        preferred_course_val = data.get('preferred_course', None)
        additional_info_val = data.get('additional_info', None)


        if not provider_age:
             return JsonResponse({'success': False, 'message': 'Age is required and must be a number.'}, status=400)


        submission = AssessmentSubmission(
            provider_first_name=data.get('provider_first_name'),
            provider_last_name=data.get('provider_last_name'),
            provider_title=data.get('provider_title'),
            provider_email=data.get('provider_email'),
            provider_phone=data.get('provider_phone'),
            
            provider_age=provider_age, 
            
            education_level=data.get('education_level'),
            
            cgpa=cgpa_val, 
            preferred_country=data.get('preferred_country'),
            preferred_course=preferred_course_val,
            additional_info=additional_info_val, 
        )

        try:
            submission.full_clean() 
            submission.save()
            return JsonResponse({'success': True, 'message': 'Submission successful!'}, status=200)
        except Exception as e:
            print(f"Database Save Error: {e}")
            return JsonResponse({'success': False, 'message': f'Submission failed: {e}'}, status=500)

    return render(request, "components/home/free_assessment/free_assessment.html")



def contact(request):
    return render(request, "components/home/contact/contact.html")



def submit_consultation_request(request):
    if request.method == "POST":

        full_name = request.POST.get('full_name')
        email = request.POST.get('email')
        phone_number = request.POST.get('phone_number')
        preferred_country = request.POST.get('preferred_country')
        study_level = request.POST.get('study_level')
        intake_year_str = request.POST.get('intake_year')
        additional_info = request.POST.get('additional_info')

        try:
            if not all([full_name, email, phone_number, preferred_country, study_level, intake_year_str]):
                return JsonResponse({'success': False, 'message': 'Missing required fields.'}, status=400)

            try:
                intake_year = int(intake_year_str)
            except ValueError:
                return JsonResponse({'success': False, 'message': 'Invalid intake year format.'}, status=400)
                

            ConsultationRequest.objects.create(
                full_name=full_name,
                email=email,
                phone_number=phone_number,
                preferred_country=preferred_country.strip(),
                study_level=study_level.strip(),
                intake_year=intake_year,
                additional_info=additional_info if additional_info else '', 
            )

            return JsonResponse({'success': True, 'message': 'Consultation request submitted successfully!'})
        
        except Exception as e:
            print(f"Error submitting request: {e}")
            return JsonResponse({'success': False, 'message': 'An unexpected error occurred.'}, status=500)