from django.urls import path
from . import views

urlpatterns = [
    path('', views.CVView.as_view(), name='index_cv'),
]