from django.http import HttpResponse

def home(request):
    return HttpResponse("Salam! Bu mənim ilk Django bloqumdur.")
