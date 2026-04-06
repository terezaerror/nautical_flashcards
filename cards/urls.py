"""URL configuration for cards app"""

from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("cards/", views.card_list, name="card_list"),
    path("cards/<int:pk>/", views.card_detail, name="card_detail"),
    path("add/", views.add_card, name="add_card"),
    path("edit/<int:pk>/", views.edit_card, name="edit_card"),
    path("favorite/<int:pk>/", views.toggle_favorite, name="toggle_favorite"),
    path("study/", views.study, name="study"),
]