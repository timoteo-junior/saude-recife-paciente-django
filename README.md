# Saúde Recife — Área do Paciente (Django)

Projeto desenvolvido para a disciplina de **Projeto Integrador (PI)** do curso de **Análise e Desenvolvimento de Sistemas (Turma ADS 185 Noite)** — Faculdade SENAC Pernambuco.

Este repositório contém a implementação individual da tela **Área do Paciente (`Minha Área`)**, desenvolvida em **Django** com integração ao banco de dados **SQLite**.

---

## Equipe e Distribuição de Telas

| Tela | Arquivo Base | Responsável |
| :--- | :--- | :--- |
| **Login** | `index.html` | Taywan Francisco |
| **Cadastro** | `cadastro.html` | Roberto Pedro |
| **Painel Admin** | `admin.html` | Ivan Roberto |
| **Área do Profissional** | `profissional.html` | Filipe José |
| **Área do Paciente** *(este repositório)* | `paciente.html` | **Timóteo Batista** |

---

## Funcionalidades Implementadas (`Área do Paciente`)

* **Pré-triagem com IA:** analisa os sintomas descritos pelo paciente, recomenda a especialidade adequada e filtra automaticamente os profissionais disponíveis.
* **Busca de Profissionais:** consulta dinâmica no banco de dados por nome do profissional e/ou especialidade.
* **Agendamento de Consultas:** grava o agendamento no banco de dados vinculando paciente, profissional, unidade de saúde e horário.
* **Meus Agendamentos e Perfil:** exibe as consultas registradas em tempo real, permite o cancelamento de atendimentos confirmados e mostra os dados cadastrais do paciente.

---

## Estrutura do Projeto

```text
saude_recife/
├── manage.py
├── saude_recife/
│   ├── settings.py
│   └── urls.py
└── atendimentos/
    ├── admin.py
    ├── models.py
    ├── urls.py
    ├── views.py
    └── templates/
        └── atendimentos/
            └── minha_area.html
```

---

## Como Executar Localmente

1. **Clone o repositório e acesse a pasta:**
   ```bash
   git clone [https://github.com/timoteo-junior/saude-recife-paciente-django.git](https://github.com/timoteo-junior/saude-recife-paciente-django.git)
   cd saude-recife-paciente-django
   ```

2. **Crie e ative um ambiente virtual, depois instale o Django:**
   ```bash
   python -m venv venv
   # Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   # Linux/Mac:
   # source venv/bin/activate

   pip install django
   ```

3. **Aplique as migrações do banco de dados:**
   ```bash
   python manage.py makemigrations atendimentos
   python manage.py migrate
   ```

4. **Inicie o servidor de desenvolvimento:**
   ```bash
   python manage.py runserver
   ```

5. **Acesse no navegador:**
   * Tela principal: `http://127.0.0.1:8000/minha-area/`