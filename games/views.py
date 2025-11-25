from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render
import random
from games.models import Trope


def index(request):
    return render(request, "games/index.html")

def  get_game_tropes(request):

    all_quote_tropes = list(Trope.objects.filter(category__name='Quotes').values())
    random.shuffle(all_quote_tropes)
    game_quote_tropes = all_quote_tropes[:5]

    all_character_tropes = list(Trope.objects.filter(category__name='Characters').values())
    random.shuffle(all_character_tropes)
    game_character_tropes = all_character_tropes[:5]

    all_action_tropes = list(Trope.objects.filter(category__name='Actions').values())
    random.shuffle(all_action_tropes)
    game_action_tropes = all_action_tropes[:4]

    all_av_tropes = list(Trope.objects.filter(category__name='A/V Gags').values())
    random.shuffle(all_av_tropes)
    game_av_tropes = all_av_tropes[:5]

    all_location_tropes = list(Trope.objects.filter(category__name='Locations').values())
    random.shuffle(all_location_tropes)
    game_location_tropes = all_location_tropes[:5]

    context = {
        'game_quote_tropes': game_quote_tropes,
        'game_character_tropes': game_character_tropes,
        'game_action_tropes': game_action_tropes,
        'game_av_tropes': game_av_tropes,
        'game_location_tropes': game_location_tropes,
    }
    return render(request, "games/game.html", context)