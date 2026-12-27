from django.core.exceptions import ValidationError
from django.db import models

from gestao.enumerations import LinguagemProgramacao
from .validacoes import validar_data


class ProjetoManager(models.Manager):
    def listar_projetos_linguagem(self, inicio, fim, linguagem):
        # projetos com tarefas daquela linguagem criadas no período
        inicio = validar_data(inicio, 'início')
        fim = validar_data(fim, 'fim')
        if fim < inicio:
            raise ValidationError('A data final não pode ser antes da inicial.')
        if linguagem not in LinguagemProgramacao.values:
            raise ValidationError(f'Linguagem inválida: {linguagem}.')

        # distinct evita repetir o projeto quando ele tem várias tarefas
        return self.filter(
            tarefas__linguagem=linguagem,
            tarefas__criacao__date__gte=inicio,
            tarefas__criacao__date__lte=fim,
        ).distinct().order_by('nome')
