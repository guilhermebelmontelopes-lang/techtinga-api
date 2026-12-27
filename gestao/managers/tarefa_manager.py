from django.core.exceptions import ValidationError
from django.db import models


class TarefaManager(models.Manager):
    def listar_tarefas_projeto(self, projeto):
        # aceita o próprio projeto ou o id dele
        modelo_projeto = self.model._meta.get_field('projeto').related_model
        if isinstance(projeto, modelo_projeto):
            projeto_id = projeto.pk
        else:
            projeto_id = projeto
        if not str(projeto_id).isdigit():
            raise ValidationError('Informe um projeto válido.')
        if not modelo_projeto.objects.filter(pk=projeto_id).exists():
            raise modelo_projeto.DoesNotExist('Projeto não encontrado.')

        return self.filter(projeto_id=projeto_id).order_by('responsavel', 'status', 'criacao')

    def listar_tarefas_colaborador(self, responsavel):
        if not isinstance(responsavel, str) or not responsavel.strip():
            raise ValidationError('Informe o nome do responsável.')

        # ordenar por status primeiro deixa as tarefas agrupadas
        return self.filter(responsavel__iexact=responsavel.strip()).order_by('status', 'criacao')

    def listar_tarefas_ano(self, ano):
        # tarefas criadas ou concluídas no ano
        no_ano = models.Q(criacao__year=ano) | models.Q(conclusao__year=ano)
        return self.filter(no_ano).select_related('projeto').order_by(
            'projeto__inicio', 'projeto_id', 'criacao')
