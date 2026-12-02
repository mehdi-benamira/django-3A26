from django.shortcuts import render
from django.http import Http404, HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from .models import Speciality

# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name}!!") #affichage du nom de l'utilisateur dans la page d'accueil 

#def listSpecialities(request):
#    liste=Speciality.objects.all() #récupération de toutes les spécialités
#    return render(request,'accounts/liste.html',{'specialities':liste}) #affichage de la liste des spécialités dans la page listSpecialities.html
class ListSpecialitiesView(ListView):
    model = Speciality
    template_name = 'accounts/liste.html'
    context_object_name = 'specialities'

class AddSpecialityView(CreateView):
    model = Speciality
    template_name = 'form.html'
    fields = '__all__'
    success_url = reverse_lazy('specialities')  # Redirect to the list of specialities after successful creation

def detailSpeciality(request, id):
    try:
      speciality=Speciality.objects.get(pk=id) #récupération de la spécialité avec l'id passé en paramètre
      liste_doc=speciality.doctors.all() #récupération de tous les docteurs ayant cette spécialité
    except Speciality.DoesNotExist:
        raise Http404("Speciality does not exist") #si la spécialité n'existe pas, on lève une exception
    return render(request,'accounts/detail_speciality.html',{'spec':speciality,'liste':liste_doc}) #affichage de la spécialité et de la liste des docteurs dans la page detailSpeciality.html