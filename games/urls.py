from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('favorite/<int:game_id>/', views.toggle_favorite, name='toggle_favorite'),
]
