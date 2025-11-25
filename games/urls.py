from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("game/", views.get_game_tropes, name="game"),
]