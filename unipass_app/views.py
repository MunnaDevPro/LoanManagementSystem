from django.shortcuts import render, get_object_or_404, redirect
from unipass_app.models import StudyDestination, FAQItem, Country_page_hero_section
import json
from django.http import JsonResponse
from unipass_app.models import AssessmentSubmission,ConsultationRequest
from urllib.parse import urlencode
import urllib.parse
from django.urls import reverse
import time

from unipass_app.models import ratting_star,SuccessStory, VisaSuccessStory,OfficeLocation, WhatsappContact, ContactDetails, SocialMediaLink, CommunitySection


def get_whatsapp_number():
    try:
        contact = WhatsappContact.objects.first()
        return contact.unipass_phone_number if contact else None
    except Exception:
        return None


def homepage(request):
    ratting = ratting_star.objects.all().first()
    destination = StudyDestination.objects.all()
    frequently_question = FAQItem.objects.all()[:5]
    context = {
        'destinations' : destination,
        'frequently_question':frequently_question,
        'ratting':ratting,
        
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


    why_choose_us_questions = list(country.why_choose_us_questions.all())

    total_length = len(why_choose_us_questions)
    half_point = (total_length + 1) // 2 

    left_column = why_choose_us_questions[:half_point]
    right_column = why_choose_us_questions[half_point:]


    context = {
        'country': country,
        'country_details' : country_details,
        'hero_images': country.hero_images.all(),
        'top_program_questions': country.top_program_questions.all(),
        'popular_universities': country.popular_universities.all(),
        'half_point_question_lenght' : half_point,
        'left_column_questions': left_column,
        'right_column_questions': right_column,
    }

    return render(request, "components/home/country/country_page.html", context)


def success_page(request):
    success_stories = VisaSuccessStory.objects.all().order_by('-id')

    success_card = SuccessStory.objects.all().order_by()

    stories_data = []
    for story in success_stories:
        stories_data.append({
            'id': story.id,
            'name': story.student_name,
            'status': story.get_visa_status_display(), 
            'raw_status': story.visa_status, 
            'flag': story.flag_emoji,
            'university': story.university_name,
            'course': story.course_name,
            'duration': story.course_duration,
            'app_date': story.application_date,
            'visa_date': story.visa_approval_date,
            'image_url': story.image.url if story.image else '', 
            'testimonial': story.testimonial_quote,
            'badge_color': story.badge_color,
        })
    
    stories_json = json.dumps(stories_data)
    
    first_story = stories_data[0] if stories_data else None

    context = {
        'stories_json_data': stories_json,
        
      
        'first_story': first_story, 
        
        'all_stories_list': success_stories,

        'success_card' : success_card
    }
    return render(request, "components/home/success/success_page.html",context)



def contact(request):
    contact_detail = ContactDetails.objects.all().first()
    join_community = CommunitySection.objects.all().first()
    office_location = OfficeLocation.objects.all().first()
    
    context = {
        'contact_detail': contact_detail,
        'header_title': contact_detail.header_title if contact_detail else None,
        'header_description': contact_detail.header_description if contact_detail else None,

        'email': contact_detail.email_address if contact_detail else None,
        'email_tagline': contact_detail.email_tagline if contact_detail else None,

        'mobile_num': contact_detail.phone_number if contact_detail else None,
        'mobile_tagline': contact_detail.phone_tagline if contact_detail else None,

        'office_name': contact_detail.office_name,
        'office_address':contact_detail.office_address,

        'live_chat': contact_detail.live_chat_availability,


        'join_community_title':join_community.title,
        'join_community_subtext':join_community.subtext,
        'join_community_follow_text':join_community.follow_text,
        'join_community_image': join_community.image.url,


        'office_title': office_location.office_address,
        'office_location': office_location.map_iframe_url


    }


    social_links = SocialMediaLink.objects.filter(is_active=True)
    
    social_context = {}
    
    for link in social_links:
        key_name = f"{link.platform}_url" 
        social_context[key_name] = link.url

    context.update(social_context)

    return render(request, "components/home/contact/contact.html", context)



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
    whatsapp_number = get_whatsapp_number() 
    TARGET_WHATSAPP_NUMBER = whatsapp_number


    name = request.GET.get('full_name', 'Applicant')
    phone_number = request.GET.get('phone_number', 'N/A')
    email = request.GET.get('email', 'N/A')
    study_level = request.GET.get('study_level', 'N/A')
    preferred_country = request.GET.get('preferred_country', 'N/A')
    intake_year = request.GET.get('intake_year', 'N/A')
    additional_info = request.GET.get('additional_info', 'N/A')

    
    message_text_for_consulation = (
    f"*{'--- 📞 New Consultation Request 📞 ---'}*"
    
    f"\n\nHello, I just submitted a consultation form and require guidance."
    
    f"\n\n*{'👤 Applicant Details:'}*" 
    f"\n  • *Name*: {name}"
    f"\n  • *Phone*: {phone_number}"
    f"\n  • *Email*: {email}"
    
    f"\n\n*{'📚 Consultation Details:'}*" 
    f"\n  • *Education Level*: {study_level}"
    f"\n  • *Preferred Country*: {preferred_country}"
    f"\n  • *Intake Year*: {intake_year}"
    
    f"\n\n*{'📝 Additional Information:'}*" 
    f"\n  • {additional_info}"
    
    f"\n\n_{'Kindly follow up with the applicant immediately for consultation.'}_"
)
   
    encoded_message_forconsultation = urllib.parse.quote(message_text_for_consulation)

    timestamp = int(time.time()) 
    whatsapp_url = f"https://wa.me/{TARGET_WHATSAPP_NUMBER}?text={encoded_message_forconsultation}&t={timestamp}"
    
    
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
    whatsapp_number = get_whatsapp_number() 
    
    TARGET_WHATSAPP_NUMBER = whatsapp_number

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


def term_and_condition(request):
    return render(request, 'components/home/terms_condition/term_and_condition_page.html')


def redirect_to_destination_view(request):
    if request.method == 'GET':
        country_slug = request.GET.get('country_slug')
        
        if country_slug:
         
            return redirect(reverse('country_details', kwargs={'slug': country_slug}))
    return redirect('homepage')