from django.urls import path
from .views import RegisterExtraView

urlpatterns = [
    path("registro-extra/", RegisterExtraView.as_view(), name="emi-registro-extra"),
]
