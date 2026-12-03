from django.contrib import admin
from .models import Agendamento, Especialidade, Profissional

admin.site.register(Especialidade)
admin.site.register(Profissional)
admin.site.register(Agendamento)