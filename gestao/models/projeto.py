from datetime import date

from django.core.exceptions import ValidationError
from django.core.validators import MinLengthValidator
from django.db import models
from django.utils import timezone

from gestao.enumerations import TipoProjeto
from gestao.managers import ProjetoManager


class Projeto(models.Model):
    codigo = models.CharField('código', max_length=20, unique=True,
                              validators=[MinLengthValidator(5)])
    nome = models.CharField(max_length=100, validators=[MinLengthValidator(5)])
    tipo_projeto = models.CharField('tipo de projeto', max_length=20,
                                    choices=TipoProjeto.choices)
    cliente = models.CharField(max_length=50, validators=[MinLengthValidator(3)])
    gerente = models.CharField(max_length=50, validators=[MinLengthValidator(3)])
    inicio = models.DateField('início')
    previsao_termino = models.DateField('previsão de término')
    fim = models.DateField(null=True, blank=True)
    orcamento = models.DecimalField('orçamento', max_digits=10, decimal_places=2)
    ativo = models.BooleanField(default=True)

    objects = ProjetoManager()

    # o importador do CSV muda para True, porque os projetos de lá já começaram
    importado = False

    def __str__(self):
        return (f'{self.cliente} | {self.nome} | {self.get_tipo_projeto_display()} | '
                f'R$ {self.orcamento} | {self.inicio:%d/%m/%Y} | '
                f'{self.previsao_termino:%d/%m/%Y}')

    def clean(self):
        super().clean()
        erros = {}
        # só compara quando o valor é mesmo uma data
        if isinstance(self.inicio, date):
            # início não pode ser no passado (só confere em data nova ou alterada)
            mudou = not Projeto.objects.filter(pk=self.pk, inicio=self.inicio).exists()
            if mudou and not self.importado and self.inicio < timezone.localdate():
                erros['inicio'] = 'O início não pode ser antes de hoje.'
            if isinstance(self.previsao_termino, date) and self.previsao_termino < self.inicio:
                erros['previsao_termino'] = 'A previsão de término não pode ser antes do início.'
            if isinstance(self.fim, date) and self.fim < self.inicio:
                erros['fim'] = 'O fim não pode ser antes do início.'
        if erros:
            raise ValidationError(erros)

    def save(self, *args, **kwargs):
        # valida tudo antes de gravar, mesmo fora do admin
        self.full_clean()
        super().save(*args, **kwargs)
