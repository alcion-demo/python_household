from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect


def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()

            # 登録直後に自動ログイン
            login(request, user)

            return redirect("/dashboard/")

    else:
        form = UserCreationForm()

    return render(
        request,
        "accounts/signup.html",
        {"form": form},
    )
