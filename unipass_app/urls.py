from django.urls import path
from unipass_app.views import homepage,country_details,success_page,submit_assessment,contact,country_page

urlpatterns = [
    
    path("", homepage, name="homepage"),
    path('country/<slug:slug>/',country_details, name='country_details'),
    path("country/", country_page, name="country_page"),
    path("success/", success_page, name="success"),
    path("assessment/", submit_assessment, name="free_assessment"),
    path("contact/", contact, name="contact"),
    # path("service/", service, name="service")




]
