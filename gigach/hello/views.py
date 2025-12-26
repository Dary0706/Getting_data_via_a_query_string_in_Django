from tkinter.font import names

from django.shortcuts import render
from django.http import HttpResponse, HttpResponseBadRequest

def main_page(request):
    return HttpResponse("<h1>Прив</h1>")

def info(request):
    host = request.META["HTTP_HOST"]  # получаем адрес сервера
    user_agent = request.META["HTTP_USER_AGENT"]  # получаем данные бразера
    path = request.path  # получаем запрошенный путь

    return HttpResponse(f"""
        <p>Host: {host}</p>
        <p>Path: {path}</p>
        <p>User-agent: {user_agent}</p>
    """)


def index(request, number):
    try:
        data = {'n' : int(number)}
        return render(request, 'index.html', context=data)
    except ValueError:
        return render(request, 'notfound.html')



# def set(request):
#     username = request.GET.get("username", "JaneDoe")
#     response = HttpResponse(f"<h1>Name:{username}</h1>")
#     response.set_cookie("username", username)
#     return response
#
# def get(request):
#     username = request.COOKIES["username"]
#     return HttpResponse(f"<h1>Name:{username}</h1>")