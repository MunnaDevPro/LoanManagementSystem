from django.shortcuts import render, get_object_or_404, redirect
from unipass_app.models import StudyDestination, FAQItem, Country_page_hero_section
import json
from django.http import JsonResponse
from unipass_app.models import AssessmentSubmission,ConsultationRequest
from urllib.parse import urlencode
import urllib.parse
from django.urls import reverse
import time

from unipass_app.models import WhatsappContact

whatsapp_number = WhatsappContact.objects.first()
TARGET_WHATSAPP_NUMBER = f"{whatsapp_number.unipass_phone_number}"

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


def success_page(request):
    return render(request, "components/home/success/success_page.html")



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

            whatsapp_data = {
                'full_name': full_name.strip(), 
                'phone_number': phone_number.strip(), 
                'email': email.strip(), 
                'study_level': study_level.strip(), 
                'preferred_country': preferred_country.strip(), 
                'intake_year': str(intake_year),
                'additional_info': additional_info if additional_info else '',
            }
        
            query_string = urlencode(whatsapp_data)

            base_url = reverse('confirmation_page_for_consultation')
            return redirect(f"{base_url}?{query_string}")


        
        except Exception as e:
            print(f"Error submitting request: {e}")
            return JsonResponse({'success': False, 'message': 'An unexpected error occurred.'}, status=500)

def confirmation_page_for_consultation(request):
    name = request.GET.get('full_name', 'Applicant')
    phone_number = request.GET.get('phone_number', 'N/A')
    email = request.GET.get('email', 'N/A')
    study_level = request.GET.get('study_level', 'N/A')
    preferred_country = request.GET.get('preferred_country', 'N/A')
    intake_year = request.GET.get('intake_year', 'N/A')
    additional_info = request.GET.get('additional_info', 'N/A')

    
    message_text_for_consulation = (
        f"Hello, I just submitted a Consultation form and require counseling."
        f"\nName: {name}"
        f"\nPhone: {phone_number}"
        f"\nEmail: {email}"
        f"\nEducation Level: {study_level}"
        f"\nPreferred Country: {preferred_country}"
        f"\nIntake Year: {intake_year}"
        f"\nAdditional Info: {additional_info}" 
    )
   
    encoded_message_forconsultation = urllib.parse.quote(message_text_for_consulation)

    timestamp = int(time.time()) 
    whatsapp_url = f"https://wa.me/{TARGET_WHATSAPP_NUMBER}?text={encoded_message_forconsultation}&t={timestamp}"
    
    # whatsapp_url = f"https://wa.me/{TARGET_WHATSAPP_NUMBER}?text={encoded_message_forconsultation}"
    
    context = {
        'name': name,
        'whatsapp_url': whatsapp_url,


    }
    response = render(request, "components/home/confirmation/confirmation_page_consultation.html", context)
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    
    return response
    
    # return render(request, "components/home/confirmation/confirmation_page.html", context)




def confirmation_page(request):
    name = request.GET.get('name', 'Applicant')
    phone = request.GET.get('phone', 'N/A')
    education = request.GET.get('education', 'N/A')
    country = request.GET.get('country', 'N/A')
    course = request.GET.get('course', 'N/A')
    cgpa = request.GET.get('cgpa', 'N/A')
    
    message_text = (
            f"*{'--- 🔔 New Assessment Submission 🔔 ---'}*"
            
            f"\n\nHello, I just submitted an assessment form and require counseling."
            
            f"\n\n*{'👤 Applicant Details:'}*" 
            f"\n  • *Name*: {name}"
            f"\n  • *Phone*: {phone}"
            
            f"\n\n*{'📚 Academic Profile:'}*" 
            f"\n  • *Education Level*: {education}"
            f"\n  • *CGPA/Result*: {cgpa}"
            
            f"\n\n*{'🌎 Study Preferences:'}*"
            f"\n  • *Preferred Country*: {country}"
            f"\n  • *Preferred Course*: {course}"
            f"\n\n_{'Kindly follow up with the applicant immediately.'}_" 
        )
    
    encoded_message = urllib.parse.quote(message_text)

    timestamp = int(time.time())
    whatsapp_url = f"https://wa.me/{TARGET_WHATSAPP_NUMBER}?text={encoded_message}&t={timestamp}"    
    context = {
        'name': name,
        'whatsapp_url': whatsapp_url,
    }
    response = render(request, "components/home/confirmation/confirmation_page.html", context)
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    
    return response
    
    # return render(request, "components/home/confirmation/confirmation_page.html", context)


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

        
        submission.full_clean() 
        submission.save()

        whatsapp_data = {
                'name': f"{submission.provider_first_name} {submission.provider_last_name}",
                'phone': submission.provider_phone,
                'education': submission.education_level,
                'country': submission.preferred_country,
                'cgpa': submission.cgpa,
                'course': submission.preferred_course if submission.preferred_course else "N/A",
            }
        
        query_string = urlencode(whatsapp_data)

        base_url = reverse('confirmation_page')
        return redirect(f"{base_url}?{query_string}")


    return render(request, "components/home/free_assessment/free_assessment.html")
