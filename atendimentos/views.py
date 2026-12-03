from django.shortcuts import get_object_or_404, render
from .models import Agendamento, Especialidade, Profissional


def garantir_dados_iniciais():
    if Especialidade.objects.exists():
        return

    dados = {
        'Clínica Geral': [
            ('Dra. Mariana Albuquerque', 'CRM-PE 18420', 'Policlínica Gouveia de Barros', 'Amanhã, 08:30'),
            ('Dr. Carlos Eduardo Vasconcelos', 'CRM-PE 21904', 'USF Santo Amaro', 'Amanhã, 14:00'),
        ],
        'Cardiologia': [
            ('Dr. Henrique Cavalcanti', 'CRM-PE 15310', 'Policlínica Lessa de Andrade', 'Sexta, 09:00'),
        ],
        'Dermatologia': [
            ('Dra. Beatriz Montenegro', 'CRM-PE 24112', 'Policlínica Waldemar de Oliveira', 'Segunda, 10:30'),
        ],
        'Ortopedia': [
            ('Dr. Rafael Barros Lima', 'CRM-PE 19875', 'Policlínica Albert Sabin', 'Amanhã, 11:00'),
        ],
    }

    for nome_esp, lista_prof in dados.items():
        esp = Especialidade.objects.create(nome=nome_esp)
        for nome_prof, crm, unidade, horario in lista_prof:
            Profissional.objects.create(
                nome=nome_prof,
                especialidade=esp,
                crm=crm,
                unidade=unidade,
                proximo_horario=horario,
            )


def identificar_especialidade_por_sintomas(texto_sintomas: str) -> str:
    texto = texto_sintomas.lower()
    if any(p in texto for p in ['coração', 'peito', 'pressão', 'palpitação', 'falta de ar']):
        return 'Cardiologia'
    if any(p in texto for p in ['pele', 'mancha', 'coceira', 'alergia', 'acne']):
        return 'Dermatologia'
    if any(p in texto for p in ['osso', 'joelho', 'coluna', 'lombar', 'torção', 'fratura']):
        return 'Ortopedia'
    return 'Clínica Geral'


def minha_area(request):
    garantir_dados_iniciais()

    paciente_nome = 'Pedro Roberto Ferreira de Lima'
    filtro_nome = request.GET.get('nome', '').strip()
    filtro_especialidade = request.GET.get('especialidade', '').strip()
    mensagem = None
    sugestao_ia = None
    abrir_agendamentos = False

    if request.method == 'POST':
        acao = request.POST.get('acao')

        if acao == 'agendar':
            profissional = get_object_or_404(Profissional, id=request.POST.get('profissional_id'))
            observacao = request.POST.get('observacao_triagem', '').strip()

            Agendamento.objects.create(
                paciente_nome=paciente_nome,
                profissional=profissional,
                data_horario=profissional.proximo_horario,
                observacao_triagem=observacao or None,
            )
            mensagem = f'Consulta agendada com {profissional.nome} ({profissional.proximo_horario}).'
            abrir_agendamentos = True

        elif acao == 'cancelar':
            agendamento = get_object_or_404(Agendamento, id=request.POST.get('agendamento_id'))
            agendamento.status = 'Cancelado'
            agendamento.save()
            mensagem = 'Agendamento cancelado com sucesso.'
            abrir_agendamentos = True

        elif acao == 'pre_triagem':
            sintomas = request.POST.get('sintomas', '').strip()
            if sintomas:
                esp_recomendada = identificar_especialidade_por_sintomas(sintomas)
                esp_obj = Especialidade.objects.filter(nome=esp_recomendada).first()
                if esp_obj:
                    filtro_especialidade = str(esp_obj.id)
                sugestao_ia = {
                    'sintomas': sintomas,
                    'especialidade': esp_recomendada,
                }

    profissionais = Profissional.objects.select_related('especialidade').all()
    if filtro_nome:
        profissionais = profissionais.filter(nome__icontains=filtro_nome)
    if filtro_especialidade:
        profissionais = profissionais.filter(especialidade_id=filtro_especialidade)

    contexto = {
        'paciente_nome': paciente_nome,
        'filtro_nome': filtro_nome,
        'filtro_especialidade': filtro_especialidade,
        'especialidades': Especialidade.objects.all(),
        'profissionais': profissionais,
        'agendamentos': Agendamento.objects.select_related('profissional', 'profissional__especialidade').all(),
        'mensagem': mensagem,
        'sugestao_ia': sugestao_ia,
        'abrir_agendamentos': abrir_agendamentos,
    }
    return render(request, 'atendimentos/minha_area.html', contexto)