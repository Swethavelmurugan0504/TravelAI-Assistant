from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import hello_api, api_home, DestinationViewSet

# DRF router for Destination CRUD
router = DefaultRouter()
router.register(r'destinations', DestinationViewSet, basename='destination')

urlpatterns = [
    path('', api_home, name='api-home'),
    path('hello/', hello_api, name='hello-api'),
]

# Include DRF router URLs
urlpatterns += router.urls


