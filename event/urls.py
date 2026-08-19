from django.urls import path
from .views import EventListView, EventCreateView, RegistrationCreateView

urlpatterns = [
    path('', EventListView.as_view(), name='event-list'),
    path('create/', EventCreateView.as_view(), name='event-create'),
    path('register/', RegistrationCreateView.as_view(), name='registration-create'),
]