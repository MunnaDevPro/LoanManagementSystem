from django.urls import path
from unipass_app.views import redirect_to_destination_view,term_and_condition, confirmation_page_for_consultation, homepage,country_details,success_page,submit_assessment,contact,submit_consultation_request,confirmation_page

urlpatterns = [
    
    path("", homepage, name="homepage"),
    path('country/<slug:slug>/',country_details, name='country_details'),
    path("success/", success_page, name="success"),
    path("assessment/", submit_assessment, name="free_assessment"),
    path("contact/", contact, name="contact"),
    path('submit-consultation/',submit_consultation_request, name='submit_consultation'),

    path('term-and-condition/', term_and_condition, name="term_and_condition"),

    path('confirmation/', confirmation_page, name="confirmation_page"),

    path('confirmation-consultation/', confirmation_page_for_consultation, name="confirmation_page_for_consultation"),

    path('select-country/', redirect_to_destination_view, name='redirect_to_destination'),


    



]
