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
    path("tournament/create/", views.tournament_create, name='tournament_create'),
    path('edit/<int:match_id>/', views.matches_edit, name='matches_edit'),
    path('tournaments/edit/<int:tournament_id>/', views.tournament_edit, name='tournament_edit'),
    path('delete/<int:match_id>/', views.match_delete, name='matches_delete'),
    path('tournaments/delete/<int:tournament_id>/', views.tournament_delete, name='tournament_delete'),
    path('register/', views.user_register, name='register')
]