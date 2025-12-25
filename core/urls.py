from django.urls import path
from .views import EventCreateAPIView
from .views import AlertListAPIView, AlertUpdateAPIView
from .views import home



urlpatterns = [
    path('', home, name="home"),
    path('events/', EventCreateAPIView.as_view()),
    path('alerts/', AlertListAPIView.as_view()),
    path('alerts/<int:pk>/', AlertUpdateAPIView.as_view()),
]
