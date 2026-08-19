from rest_framework import serializers
from django.contrib.auth.models import User
from event.models import Event, Registration

class EventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = ['id', 'title', 'description', 'date', 'location', 'organization_id', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

class CreateEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = Event
        fields = ['title', 'description', 'date', 'location', 'organization_id']
    
    def create(self, validated_data):
        event = Event.objects.create(**validated_data)
        return event

class RegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Registration
        fields = ['id', 'event', 'user', 'registered_at']
        read_only_fields = ['id', 'registered_at']
    
    def create(self, validated_data):
        registration = Registration.objects.create(**validated_data)
        return registration