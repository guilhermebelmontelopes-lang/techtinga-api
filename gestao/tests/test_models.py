from datetime import timedelta

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.utils import timezone

from .dados import HOJE, criar_projeto, criar_tarefa


class ProjetoTest(TestCase):
    def assert_erro(self, campo, **mudancas):
        with self.assertRaises(ValidationError) as erro:
            criar_projeto(**mudancas)
        self.assertIn(campo, erro.exception.message_dict)

    def test_projeto_valido(self):
        self.assertIn('Projeto teste', str(criar_projeto()))

    def test_codigo_curto(self):
        self.assert_erro('codigo', codigo='123')

    def test_codigo_repetido(self):
        criar_projeto()
        self.assert_erro('codigo')

    def test_nome_longo(self):
        self.assert_erro('nome', nome='a' * 101)

    def test_tipo_invalido(self):
        self.assert_erro('tipo_projeto', tipo_projeto='JOGO')

    def test_inicio_no_passado(self):
        self.assert_erro('inicio', inicio=HOJE - timedelta(days=1))

    def test_previsao_antes_do_inicio(self):
        self.assert_erro('previsao_termino', previsao_termino=HOJE - timedelta(days=1))

    def test_fim_antes_do_inicio(self):
        self.assert_erro('fim', fim=HOJE - timedelta(days=1))


class TarefaTest(TestCase):
    def setUp(self):
        self.projeto = criar_projeto()

    def assert_erro(self, campo, **mudancas):
        with self.assertRaises(ValidationError) as erro:
            criar_tarefa(self.projeto, **mudancas)
        self.assertIn(campo, erro.exception.message_dict)

    def test_tarefa_valida(self):
        self.assertIn('Ana Souza', str(criar_tarefa(self.projeto)))

    def test_prioridade_zero(self):
        self.assert_erro('prioridade', prioridade=0)

    def test_prioridade_seis(self):
        self.assert_erro('prioridade', prioridade=6)

    def test_horas_negativas(self):
        self.assert_erro('horas_registradas', horas_registradas=-1)

    def test_linguagem_invalida(self):
        self.assert_erro('linguagem', linguagem='RUBY')

    def test_status_invalido(self):
        self.assert_erro('status', status='FINISHED')

    def test_descricao_longa(self):
        self.assert_erro('descricao', descricao='a' * 1001)

    def test_criacao_antes_do_projeto(self):
        self.assert_erro('criacao', criacao=timezone.now() - timedelta(days=2))

    def test_conclusao_antes_da_criacao(self):
        self.assert_erro('conclusao', conclusao=timezone.now() - timedelta(days=1))

    def test_projeto_inativo(self):
        self.projeto.ativo = False
        self.projeto.save()
        self.assert_erro('projeto')

    def test_projeto_finalizado(self):
        self.projeto.fim = HOJE
        self.projeto.save()
        self.assert_erro('projeto')
