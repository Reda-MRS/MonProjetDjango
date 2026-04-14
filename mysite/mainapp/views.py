from django.shortcuts import render

# Create your views here.
def home(request):
    # Cette fonction va renvoyer notre page HTML
    return render(request, 'home.html')