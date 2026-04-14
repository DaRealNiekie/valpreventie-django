from django.shortcuts import render
import datetime


def tijd():
    return datetime.datetime.now()


def home(request):
	context = {
		"nu": tijd(),
	}
	return render(request, "home/index.html", context)

