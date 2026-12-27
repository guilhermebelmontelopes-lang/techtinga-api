from django.contrib import admin

from gestao.models import Projeto, Tarefa


class TarefaInline(admin.StackedInline):
    # tarefas aparecem dentro da página do projeto
    model = Tarefa
    extra = 0


@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    list_display = ['codigo', 'nome', 'tipo_projeto', 'cliente', 'gerente', 'inicio',
                    'previsao_termino', 'ativo']
    list_filter = ['tipo_projeto', 'ativo', 'gerente']
    search_fields = ['codigo', 'nome', 'cliente', 'gerente']
    inlines = [TarefaInline]


@admin.register(Tarefa)
class TarefaAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'projeto', 'linguagem', 'status', 'prioridade',
                    'responsavel', 'criacao']
    list_filter = ['status', 'linguagem', 'prioridade']
    search_fields = ['titulo', 'responsavel', 'projeto__nome', 'projeto__codigo']
