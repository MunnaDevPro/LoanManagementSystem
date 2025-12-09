from django.urls import path
from unipass_app.views import homepage,country_page,success_page,free_assessment,contact

urlpatterns = [
    
    path("", homepage, name="homepage"),
    path("country/", country_page, name="country_page"),
    path("success/", success_page, name="success"),
    path("assessment/", free_assessment, name="free_assessment"),
    path("contact/", contact, name="contact"),
    # path("service/", service, name="service")




]
