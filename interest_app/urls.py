from django.urls import path
from interest_app.views import interest_home
urlpatterns = [
    path("", interest_home, name="interest_home"),
]
