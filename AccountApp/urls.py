from django.urls import path
from .views import *

urlpatterns = [
    path('home/<str:name>/', home, name='homepage'),
    path('specialities/', ListSpecialitiesView.as_view(), name='specialities'),
    path('specialities/<int:id>/', detailSpeciality, name='detail_speciality'),
    path('specialities/create/', AddSpecialityView.as_view(), name='create_speciality'),
]