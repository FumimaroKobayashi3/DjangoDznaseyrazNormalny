from django.urls import path
from . import views

urlpatterns = [
    path('', views.matches, name='matches'),
    path('live/', views.live, name='live'),
    path('future/', views.future, name='future'),
    path('<int:match_id>/', views.match_det, name='match_det'),
    path('tournaments/', views.tournaments, name='tournaments'),
    path('tournaments/<int:tournament_id>/', views.tournament_det, name='tournament_det'),
    path("create/", views.matches_create, name='matches_create'),
    path("tournament/create/", views.tournament_create, name='tournament_create')
]