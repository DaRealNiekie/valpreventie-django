from django.shortcuts import render
from django.http import HttpResponse
import datetime
from .models import Question
from django.http import Http404

def tijd():
    return datetime.datetime.now()


def home(request):
	context = {
		"nu": tijd(),
	}
	return render(request, "home/index.html", context)

def detail(request, question_id):
    return HttpResponse("You're looking at question %s." % question_id)


def results(request, question_id):
    response = "You're looking at the results of question %s."
    return HttpResponse(response % question_id)


def vote(request, question_id):
    return HttpResponse("You're voting on question %s." % question_id)

def index(request):
    latest_question_list = Question.objects.order_by("pub_date")[:5]
    context = {"latest_question_list": latest_question_list}
    return render(request, "home/index.html", context)

# ...
def detail(request, question_id):
    try:
        question = Question.objects.get(pk=question_id)
    except Question.DoesNotExist:
        raise Http404("Question does not exist")
    return render(request, "home/detail.html", {"question": question})