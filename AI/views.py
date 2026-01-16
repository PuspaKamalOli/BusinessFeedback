from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def ai_view(request):
    return HttpResponse("welcome to the AI view.")
