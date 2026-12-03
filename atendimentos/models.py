from django.db import models


class Especialidade(models.Model):
    nome = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ['nome']
        verbose_name = 'Especialidade'
        verbose_name_plural = 'Especialidades'

    def __str__(self):
        return self.nome


class Profissional(models.Model):
    nome = models.CharField(max_length=150)
    especialidade = models.ForeignKey(
        Especialidade,
        on_delete=models.CASCADE,
        related_name='profissionais'
    )
    crm = models.CharField(max_length=30)
    unidade = models.CharField(max_length=120, default='Policlínica Centro - Recife')
    proximo_horario = models.CharField(max_length=50, default='Amanhã, 09:00')

    class Meta:
        ordering = ['nome']
        verbose_name = 'Profissional'
        verbose_name_plural = 'Profissionais'

    def __str__(self):
        return f"{self.nome} - {self.especialidade.nome}"


class Agendamento(models.Model):
    STATUS_CHOICES = [
        ('Confirmado', 'Confirmado'),
        ('Cancelado', 'Cancelado'),
    ]

    paciente_nome = models.CharField(max_length=150, default='Pedro Roberto Ferreira de Lima')
    profissional = models.ForeignKey(
        Profissional,
        on_delete=models.CASCADE,
        related_name='agendamentos'
    )
    data_horario = models.CharField(max_length=60)
    observacao_triagem = models.TextField(blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Confirmado')
    criado_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-criado_em']
        verbose_name = 'Agendamento'
        verbose_name_plural = 'Agendamentos'

    def __str__(self):
        return f"{self.paciente_nome} -> {self.profissional.nome} ({self.status})"