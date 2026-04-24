
from django.urls import path, include

from . import views

urlpatterns = [
    path("greet/person", views.hello_world_views, name="greet"),
        path("", views.hello_beverly_views, name="person"),
        path("index", views.index, name="index"),
        
        
    
    
]