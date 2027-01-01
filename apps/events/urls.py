from django.urls import path
from . import views
from events.apps import EventsConfig

app_name = EventsConfig.name


# urlpatterns = [
#     path('', views.event_list, name='event_list'),
#     path('event/<int:pk>/', views.event_detail, name='event_detail'),
# ]

