from django.http import HttpResponse 

from django.shortcuts import render

def hello_world_views(request):
    return HttpResponse("Hello world")


def hello_beverly_views(request):
    return HttpResponse("Hello beverly")

def index(request):
    return render(request, "todos/index.html")