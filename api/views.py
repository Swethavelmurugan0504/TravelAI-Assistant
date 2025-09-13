from django.http import JsonResponse
from rest_framework import viewsets
from .models import Destination
from .serializers import DestinationSerializer

# Simple test API
def hello_api(request):
    return JsonResponse({"message": "Hello Travel AI Assistant"})

# API home
def api_home(request):
    return JsonResponse({"message": "Welcome to TravelAI API!"})

# Destination CRUD via DRF
class DestinationViewSet(viewsets.ModelViewSet):
    queryset = Destination.objects.all()
    serializer_class = DestinationSerializer


