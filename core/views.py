from rest_framework import generics, filters
from rest_framework.permissions import IsAuthenticated
from .models import Event, Alert
from .serializers import EventSerializer, AlertSerializer
from .permissions import IsAdmin
from django.shortcuts import render



def home(request):
    return render(request, "home.html")


class EventCreateAPIView(generics.CreateAPIView):
    queryset = Event.objects.all()
    serializer_class = EventSerializer


class AlertListAPIView(generics.ListAPIView):
    queryset = Alert.objects.select_related('event').all()
    serializer_class = AlertSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['status', 'event__severity']


class AlertUpdateAPIView(generics.UpdateAPIView):
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer
    permission_classes = [IsAuthenticated, IsAdmin]
