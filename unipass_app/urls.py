from django.urls import path
from unipass_app.views import homepage,country_page

urlpatterns = [
    
    path("", homepage, name="homepage"),
    path("country/", country_page, name="country_page")


]
