from django.shortcuts import render
from django.http import Http404, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse
monthy_challenges = {
    "january": "Eat no meat for the entiry month!",
    "february": "walk for at least 20 min every day!",
    "march": "Learn Django for at least 20 min at day",
    "aprial": "Eat no meat for the entiry month!",
    "may": "walk for at least 20 min every day!",
    "june": "Learn Django for at least 20 min at day",
    "july": "walk for at least 20 min every day!",
    "august": "Eat no meat for the entiry month!",
    "september": "Eat no meat for the entiry month!",
    "october":  "Eat no meat for the entiry month!",
    "november": "Learn Django for at least 20 min at day",
    "december":  None,
}

# Create your views here.


def index(request):
    months = list(monthy_challenges.keys())
    return render(request, "challenges/index.html", {
        "months": months
    })


def monthy_challenge_by_number(request, month):
    months = list(monthy_challenges.keys())

    if month > len(months):
        return HttpResponseNotFound("<h1>Invalid month!</h1>")

    forward_month = months[month - 1]
    redirect_path = reverse("month-challenge", args=[forward_month])

    return HttpResponseRedirect(redirect_path)


def monthy_challenge(request, month):
    try:
        challenge_text = monthy_challenges[month]
        return render(request, "challenges/challenge.html", {
            "text": challenge_text,
            "month": month
        })
    except:
        raise Http404()
        