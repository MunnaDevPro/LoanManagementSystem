from unipass_app.models import SocialMediaLink,StudyDestination, Footer_data
def all_destination(request):

    destinations = StudyDestination.objects.all()
    return {
        'destinations': destinations,
    }



def footer_left_section_info(request):

    social_media_link = SocialMediaLink.objects.all()
    return {
        'social_media_link': social_media_link,
    }


def footer_data(request):
    footer_data_obj = Footer_data.objects.all().first()
    
    if footer_data_obj:
        return {
            'footer_address': footer_data_obj.address,
            'footer_email': footer_data_obj.email,
            'footer_phone': footer_data_obj.phone,
            'footer_company_name': footer_data_obj.company_name,
            'footer_year':footer_data_obj.year,
            'footer_company_name_url':footer_data_obj.company_name_url
        }
    else:

        return {
            'footer_address': 'Good luck center, 151/7 (5th Floor) Panthapath Signal, Green Rd, Dhaka, Bangladesh', 
            'footer_email': 'contact.unipass@gmail.com',
            'footer_phone': '+880 1886-858272',
            'footer_company_name': 'Intelligent Systems & Solutions Ltd-(ISSL)',
            'footer_year':2025,
            'footer_company_name_url':'https://www.intelligentsystemsltd.com/',


        }