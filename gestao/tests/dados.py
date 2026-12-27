from datetime import timedelta

from django.utils import timezone

from gestao.models import Projeto, Tarefa

HOJE = timezone.localdate()


def dados_projeto(**mudancas):
    dados = {'codigo': 'PRJ-TESTE-1', 'nome': 'Projeto teste', 'tipo_projeto': 'WEB',
             'cliente': 'Cliente', 'gerente': 'Gerente', 'inicio': HOJE,
             'previsao_termino': HOJE + timedelta(days=30), 'orcamento': '1000.00'}
    dados.update(mudancas)
    return dados


def dados_tarefa(projeto, **mudancas):
    dados = {'projeto': projeto, 'titulo': 'Tarefa teste', 'linguagem': 'PYTHON',
             'estimativa_horas': 10, 'horas_registradas': 4, 'prioridade': 3,
             'status': 'DOING', 'responsavel': 'Ana Souza',
             'criacao': timezone.now() + timedelta(days=1)}
    dados.update(mudancas)
    return dados


def criar_projeto(**mudancas):
    return Projeto.objects.create(**dados_projeto(**mudancas))


def criar_tarefa(projeto, **mudancas):
    return Tarefa.objects.create(**dados_tarefa(projeto, **mudancas))
