from django.urls import path
from . import views

app_name = 'website'

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('events/', views.events, name='events'),
    path('events/lion-cup/', views.lion_cup_landing, name='lion_cup_landing'),
    path('events/<int:pk>/', views.event_detail, name='event_detail'),
    path('news/', views.news_list, name='news_list'),
    path('news/<int:pk>/', views.news_detail, name='news_detail'),
    path('certificate/', views.certificate_verify, name='certificate'),
    path('contact/', views.contact, name='contact'),
]
