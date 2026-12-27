import csv
import tempfile
from io import StringIO
from pathlib import Path

from django.conf import settings
from django.core.management import call_command
from django.test import TestCase, override_settings

from gestao.models import Projeto, Tarefa

LINHA = {
    'projeto_codigo': 'PRJ-CSV-01', 'projeto_nome': 'Projeto do CSV',
    'projeto_tipo_projeto': 'API', 'projeto_cliente': 'Cliente',
    'projeto_gerente': 'Gerente', 'projeto_inicio': '2026-02-01',
    'projeto_previsao_termino': '2026-08-01', 'projeto_fim': '',
    'projeto_orcamento': '500.00', 'projeto_ativo': 'True',
    'tarefa_titulo': 'Tarefa do CSV', 'tarefa_descricao': '',
    'tarefa_linguagem': 'PYTHON', 'tarefa_estimativa_horas': '8',
    'tarefa_horas_registradas': '2', 'tarefa_prioridade': '2',
    'tarefa_status': 'PENDING', 'tarefa_responsavel': 'Bruno Costa',
    'tarefa_criacao': '2026-03-01T09:00:00', 'tarefa_conclusao': '',
}


class ImportacaoTest(TestCase):
    def importar(self, **mudancas):
        # usa uma pasta temporária para não mexer nos arquivos do projeto
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / 'teste.csv'
            with open(caminho, 'w', encoding='utf-8', newline='') as arquivo:
                escritor = csv.DictWriter(arquivo, fieldnames=LINHA)
                escritor.writeheader()
                escritor.writerow({**LINHA, **mudancas})
            with override_settings(BASE_DIR=Path(pasta)):
                call_command('importar_csv', csv=str(caminho), stdout=StringIO())
            return (Path(pasta) / 'linhas_descartadas.csv').read_text(encoding='utf-8-sig')

    def assert_descartada(self, campo, **mudancas):
        relatorio = self.importar(**mudancas)
        self.assertEqual(Tarefa.objects.count(), 0)
        self.assertIn(campo, relatorio)

    def test_linha_valida(self):
        self.importar()
        self.assertEqual(Tarefa.objects.count(), 1)

    def test_nao_duplica(self):
        self.importar()
        self.importar()
        self.assertEqual(Tarefa.objects.count(), 1)

    def test_ruby(self):
        self.assert_descartada('linguagem', tarefa_linguagem='RUBY')

    def test_finished(self):
        self.assert_descartada('status', tarefa_status='FINISHED')

    def test_prioridades_erradas(self):
        for valor in ['0', '6', '9']:
            self.assert_descartada('prioridade', tarefa_prioridade=valor)

    def test_horas_negativas(self):
        self.assert_descartada('estimativa_horas', tarefa_estimativa_horas='-3')

    def test_campo_vazio(self):
        self.assert_descartada('titulo', tarefa_titulo='')

    def test_data_invalida(self):
        self.assert_descartada('criacao', tarefa_criacao='10/10/2026')

    def test_projeto_inativo(self):
        self.assert_descartada('projeto', projeto_ativo='False')

    def test_projeto_finalizado(self):
        self.assert_descartada('projeto', projeto_fim='2026-05-01')

    def test_arquivo_do_professor(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = str(settings.BASE_DIR / 'techtinga.csv')
            with override_settings(BASE_DIR=Path(pasta)):
                call_command('importar_csv', csv=caminho, stdout=StringIO())
        self.assertEqual(Tarefa.objects.count(), 658)
        self.assertEqual(Projeto.objects.count(), 27)
