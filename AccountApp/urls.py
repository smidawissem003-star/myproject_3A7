from django.urls import path
from.views import *
urlpatterns = [
    path('home/<str:name>/',home,name='homePage'),
    path('doctors/',listDoctor,name='listedoctors'),
    path('doctors/<int:id>',detailDoctor,name='detaildoctor'),
]