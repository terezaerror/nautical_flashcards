"""Views for NautCards application"""

from django.shortcuts import render, get_object_or_404, redirect
from .models import Card
from .forms import CardForm
import random


def home(request):
    return render(request, "cards/home.html")


def card_list(request):
    cards = Card.objects.all()
    return render(request, "cards/card_list.html", {"cards": cards})


def card_detail(request, pk):
    card = get_object_or_404(Card, pk=pk)
    return render(request, "cards/card_detail.html", {"card": card})


def add_card(request):
    form = CardForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("card_list")
    return render(request, "cards/form.html", {"form": form})


def edit_card(request, pk):
    card = get_object_or_404(Card, pk=pk)
    form = CardForm(request.POST or None, instance=card)
    if form.is_valid():
        form.save()
        return redirect("card_detail", pk=pk)
    return render(request, "cards/form.html", {"form": form})


def toggle_favorite(request, pk):
    card = get_object_or_404(Card, pk=pk)
    card.is_favorite = not card.is_favorite
    card.save()
    return redirect("card_detail", pk=pk)


def study(request):
    card_id = request.GET.get("card")
    only_favorites = request.GET.get("favorites") == "1"

    if only_favorites:
        cards = Card.objects.filter(is_favorite=True)
    else:
        cards = Card.objects.all()

    if not cards:
        return render(request, "cards/study.html", {
            "card": None,
            "show_answer": False,
            "only_favorites": only_favorites
        })

    if card_id:
        card = Card.objects.get(id=card_id)
    else:
        card = random.choice(cards)

    show_answer = request.GET.get("show") == "1"

    return render(request, "cards/study.html", {
        "card": card,
        "show_answer": show_answer,
        "only_favorites": only_favorites
    })