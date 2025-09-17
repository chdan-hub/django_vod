"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from http.client import responses

from django.contrib import admin
from django.http import HttpResponse, Http404
from django.urls import path
from django.shortcuts import render

from bookmark import views

movie_list = [
    {'title': '귀멸의 칼날', 'director': '탄지로'},
    {'title': '미션 임파서블', 'director': '몰루'},
    {'title': '플로우', 'director': '꽃향기'},
    {'title': '좀비딸', 'director': '아빠'}
]

def index(request):
    return HttpResponse("<h1>Hello world</h1>")

def book_list(request):
    # book_text = ''
    #
    # for i in range(0,10):
    #     book_text += f'book_{i}<br>'

    return render(request, 'book_list.html', {'range' : range(0,10)})

def book(request, num):
    return render(request, 'book_detail.html', {'num' : num})

def language(request, lang):
    return HttpResponse(f'<h1>{lang} 언어 페이지입니다.</h1>')

def movies(request):
    # movie_titles = [
    #     f'<a href="/movie/{index}/">{movie["title"]}</a>'
    #     for index, movie in enumerate(movie_list)
    # ]

    # movie_titles = []
    # for movie in movie_list:
    #     movie_titles.append(movie['title'])

    # response_text = '<br>'.join(movie_titles)
    #
    # return HttpResponse(response_text)
    return render(request, 'movies.html', {'movie_list' : movie_list})


def movie_detail(request, index):
    if index > len(movie_list) - 1:
        raise Http404

    movie = movie_list[index]

    return render(request, 'movie.html', {'movie' : movie})


def gugu(request, num):
    context = {
        'num' : num,
        'results' : [num * i for i in range(1, 10)]
    }
    return  render(request, 'gugu.html', context)

urlpatterns = [
    path('admin/', admin.site.urls),
    # path('', index),
    # path('book_list/', book_list),
    # path('book_list/<int:num>/', book),
    # path('language/<str:lang>/', language),
    # path('movie/', movies),
    # path('movie/<int:index>/', movie_detail),
    # path('gugu/<int:num>/', gugu),
    path('bookmark/', views.bookmark_list),
    path('bookmark/<int:pk>/', views.bookmark_detail),
]
