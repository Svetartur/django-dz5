import random
from datetime import date
from django.shortcuts import render

def home(request):
    weekdays = ["понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье"]
    quotes = [
        "Большие дела начинаются с маленьких шагов.",
        "Знание — сила.",
        "Не ошибается тот, кто ничего не делает.",
        "Лучшее время начать — сейчас."
    ]
    return render(request, "home.html", {
        "weekday": weekdays[date.today().weekday()],
        "quote": random.choice(quotes)
    })
