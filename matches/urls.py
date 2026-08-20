from django.urls import path
from . import views

urlpatterns = [
    path('', views.matches, name='matches'),
    path('live/', views.live, name='live'),
    path('future/', views.future, name='future'),
    path('matches/<int:match_id>/', views.match_det, name='match_det')
]