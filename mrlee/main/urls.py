from django.urls import path,include
from .import views

urlpatterns = [
    path('',views.index),
    path('about',views.about),
    path('upload',views.upload),
    path('search/',views.search),
    path('search/search_results',views.search_results,name="search_results")
]
