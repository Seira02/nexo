from django.urls import path
from .views import dashboard, live_api

urlpatterns = [
    path("", dashboard),
    path("api/live/", live_api),
]
