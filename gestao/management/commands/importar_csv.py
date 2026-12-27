import csv

from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from gestao.models import Projeto, Tarefa


def data_hora(texto):
    # vazio vira None; texto errado segue como está para o model recusar
    if not texto:
        return None
    try:
        valor = parse_datetime(texto)
    except ValueError:
        return texto
    if valor is None:
        return texto
    return timezone.make_aware(valor) if timezone.is_naive(valor) else valor


def buscar_ou_criar_projeto(linha):
    codigo = linha['projeto_codigo'].strip()
    projeto = Projeto.objects.filter(codigo=codigo).first()
    if projeto:
        return projeto
    projeto = Projeto(
        codigo=codigo,
        nome=linha['projeto_nome'].strip(),
        tipo_projeto=linha['projeto_tipo_projeto'].strip(),
        cliente=linha['projeto_cliente'].strip(),
        gerente=linha['projeto_gerente'].strip(),
        inicio=linha['projeto_inicio'].strip(),
        previsao_termino=linha['projeto_previsao_termino'].strip(),
        fim=linha['projeto_fim'].strip() or None,
        orcamento=linha['projeto_orcamento'].strip(),
        ativo=linha['projeto_ativo'].strip(),
    )
    # dados antigos: não cobra início a partir de hoje
    projeto.importado = True
    projeto.save()
    return projeto


def criar_tarefa(projeto, linha):
    dados = {
        'projeto': projeto,
        'titulo': linha['tarefa_titulo'].strip(),
        'descricao': linha['tarefa_descricao'].strip(),
        'linguagem': linha['tarefa_linguagem'].strip(),
        'estimativa_horas': linha['tarefa_estimativa_horas'].strip(),
        'horas_registradas': linha['tarefa_horas_registradas'].strip(),
        'prioridade': linha['tarefa_prioridade'].strip(),
        'status': linha['tarefa_status'].strip(),
        'responsavel': linha['tarefa_responsavel'].strip(),
        'criacao': data_hora(linha['tarefa_criacao'].strip()),
        'conclusao': data_hora(linha['tarefa_conclusao'].strip()),
    }
    # se a mesma tarefa já existe, não grava de novo
    tarefa = Tarefa(**dados)
    tarefa.full_clean()
    repetida = Tarefa.objects.filter(
        **{campo: getattr(tarefa, campo) for campo in dados}).exists()
    if repetida:
        raise ValidationError('Tarefa já importada.')
    tarefa.save()


def motivo(erro):
    if hasattr(erro, 'message_dict'):
        return '; '.join(f'{campo}: {" ".join(msgs)}' for campo, msgs in erro.message_dict.items())
    return '; '.join(erro.messages)


class Command(BaseCommand):
    help = 'Importa projetos e tarefas do arquivo CSV.'

    def add_arguments(self, parser):
        parser.add_argument('--csv', default=str(settings.BASE_DIR / 'techtinga.csv'))

    def handle(self, *args, **options):
        salvas = 0
        descartadas = []
        try:
            arquivo = open(options['csv'], encoding='utf-8-sig', newline='')
        except FileNotFoundError:
            raise CommandError(f'Arquivo não encontrado: {options["csv"]}')

        with arquivo:
            # a linha 1 é o cabeçalho
            for numero, linha in enumerate(csv.DictReader(arquivo), start=2):
                erro_linha = None
                with transaction.atomic():
                    try:
                        projeto = buscar_ou_criar_projeto(linha)
                        # bloco interno: se só a tarefa falhar, o projeto válido fica
                        with transaction.atomic():
                            criar_tarefa(projeto, linha)
                        salvas += 1
                    except ValidationError as erro:
                        erro_linha = motivo(erro)
                if erro_linha:
                    descartadas.append((numero, erro_linha))
                    self.stdout.write(f'Linha {numero} descartada: {erro_linha}')

        relatorio = settings.BASE_DIR / 'linhas_descartadas.csv'
        with open(relatorio, 'w', encoding='utf-8-sig', newline='') as saida:
            escritor = csv.writer(saida)
            escritor.writerow(['linha', 'motivo'])
            escritor.writerows(descartadas)

        self.stdout.write(self.style.SUCCESS(
            f'Tarefas salvas: {salvas} | Linhas descartadas: {len(descartadas)} | '
            f'Projetos no banco: {Projeto.objects.count()}'))
