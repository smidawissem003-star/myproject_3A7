from django.shortcuts import render
from django.http import HttpResponse
from.models import Doctor
from django.views.generic import ListView
# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name}")
def listDoctor(request):
    liste=Doctor.objects.all()
    return render(request, 'account/liste.html', {
        'doctors':liste 
    
    })  
def detailDoctor(req,id):
    try:
       doctor=Doctor.objects.get(pk=id)
       liste_app=doctor.appointements.all()
    except Doctor.DoesNotExist:
       raise Http404("le docteur n'existe pas")
    return render(req,'accounts/detail_doctor.html', {
        'doc': doctor , 'liste':liste_app
    })