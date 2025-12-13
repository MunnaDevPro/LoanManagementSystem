from django.urls import path
from unipass_app.views import confirmation_page_for_consultation, homepage,country_details,success_page,submit_assessment,contact,submit_consultation_request,confirmation_page

urlpatterns = [
    
    path("", homepage, name="homepage"),
    path('country/<slug:slug>/',country_details, name='country_details'),
    path("success/", success_page, name="success"),
    path("assessment/", submit_assessment, name="free_assessment"),
    path("contact/", contact, name="contact"),
    path('submit-consultation/',submit_consultation_request, name='submit_consultation'),

    path('confirmation/', confirmation_page, name="confirmation_page"),

    path('confirmation-consultation/', confirmation_page_for_consultation, name="confirmation_page_for_consultation")


    



]
