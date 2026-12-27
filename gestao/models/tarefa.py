from datetime import datetime

from django.core.exceptions import ValidationError
from django.core.validators import (MaxLengthValidator, MaxValueValidator,
                                    MinLengthValidator, MinValueValidator)
from django.db import models
from django.utils import timezone

from gestao.enumerations import LinguagemProgramacao, Status
from gestao.managers import TarefaManager
from .projeto import Projeto


def com_fuso(valor):
    # coloca o fuso em datas sem fuso, para dar para comparar
    if timezone.is_naive(valor):
        return timezone.make_aware(valor)
    return valor


class Tarefa(models.Model):
    projeto = models.ForeignKey(Projeto, on_delete=models.CASCADE, related_name='tarefas')
    titulo = models.CharField('título', max_length=100, validators=[MinLengthValidator(5)])
    descricao = models.TextField('descrição', max_length=1000, blank=True,
                                 validators=[MaxLengthValidator(1000)])
    linguagem = models.CharField(max_length=20, choices=LinguagemProgramacao.choices)
    estimativa_horas = models.PositiveIntegerField('estimativa em horas')
    horas_registradas = models.PositiveIntegerField(default=0)
    prioridade = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)])
    status = models.CharField(max_length=20, choices=Status.choices)
    responsavel = models.CharField('responsável', max_length=50,
                                   validators=[MinLengthValidator(3)])
    criacao = models.DateTimeField('criação')
    conclusao = models.DateTimeField('conclusão', null=True, blank=True)

    objects = TarefaManager()

    def __str__(self):
        criacao = timezone.localtime(com_fuso(self.criacao)).strftime('%d/%m/%Y')
        conclusao = 'sem conclusão'
        if self.conclusao:
            conclusao = timezone.localtime(com_fuso(self.conclusao)).strftime('%d/%m/%Y')
        return (f'{self.responsavel} | {self.get_linguagem_display()} | {self.titulo} | '
                f'{criacao} | {conclusao} | {self.estimativa_horas}h | '
                f'{self.get_status_display()}')

    def clean(self):
        super().clean()
        erros = {}
        # no admin o projeto pode estar na tela e ainda não ter sido salvo
        projeto = self._state.fields_cache.get('projeto')
        if projeto is None and self.projeto_id:
            projeto = self.projeto

        if isinstance(self.criacao, datetime):
            criacao = com_fuso(self.criacao)
            if isinstance(self.conclusao, datetime) and com_fuso(self.conclusao) < criacao:
                erros['conclusao'] = 'A conclusão não pode ser antes da criação.'
            if projeto and timezone.localtime(criacao).date() < projeto.inicio:
                erros['criacao'] = 'A tarefa não pode ser criada antes do início do projeto.'

        # projeto parado não recebe tarefa nova (nem tarefa vinda de outro projeto)
        if projeto and (not projeto.ativo or projeto.fim):
            tarefa_nova = not Tarefa.objects.filter(pk=self.pk, projeto_id=projeto.pk).exists()
            if tarefa_nova:
                erros['projeto'] = 'Projeto inativo ou finalizado não aceita tarefas.'

        if erros:
            raise ValidationError(erros)

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)
