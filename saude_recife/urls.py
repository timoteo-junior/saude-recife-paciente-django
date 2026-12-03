from django.contrib import admin
from django.urls import path
from atendimentos.views import minha_area

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', minha_area, name='home'),
    path('minha-area/', minha_area, name='minha_area'),
]