from rest_framework import serializers
from .models import Destination, TravelTip

class TravelTipSerializer(serializers.ModelSerializer):
    class Meta:
        model = TravelTip
        fields = ['id', 'tip']

class DestinationSerializer(serializers.ModelSerializer):
    tips = TravelTipSerializer(many=True, read_only=True)

    class Meta:
        model = Destination
        fields = ['id', 'name', 'country', 'description', 'rating', 'tips']
