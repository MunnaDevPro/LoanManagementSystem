from django.urls import path
from unipass_app.views import homepage

urlpatterns = [
    
    path("", homepage, name="homepage")


]
