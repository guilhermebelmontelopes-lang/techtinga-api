from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework.authtoken.models import Token
from rest_framework.test import APITestCase

from .dados import criar_projeto, criar_tarefa, dados_projeto


class CrudTest(APITestCase):
    def setUp(self):
        self.projeto = criar_projeto()
        self.url = f'/api/projetos/{self.projeto.pk}/'

    def entrar(self, usuario):
        token = Token.objects.create(user=usuario)
        self.client.credentials(HTTP_AUTHORIZATION=f'Token {token.key}')

    def entrar_admin(self):
        self.entrar(User.objects.create_superuser('chefe', password='senha-teste-123'))

    def test_sem_token(self):
        self.assertEqual(self.client.get('/api/projetos/').status_code, 401)

    def test_pegar_token(self):
        User.objects.create_user('aluno', password='senha-teste-123')
        resposta = self.client.post('/api/token/',
                                    {'username': 'aluno', 'password': 'senha-teste-123'})
        self.assertIn('token', resposta.data)

    def test_sem_permissao(self):
        self.entrar(User.objects.create_user('aluno', password='senha-teste-123'))
        resposta = self.client.post('/api/projetos/', dados_projeto(codigo='PRJ-NOVO'))
        self.assertEqual(resposta.status_code, 403)

    def test_criar(self):
        self.entrar_admin()
        resposta = self.client.post('/api/projetos/', dados_projeto(codigo='PRJ-NOVO'))
        self.assertEqual(resposta.status_code, 201)
        self.assertTrue(resposta.data['ativo'])

    def test_listar_e_ver(self):
        self.entrar_admin()
        self.assertEqual(self.client.get('/api/projetos/').status_code, 200)
        self.assertEqual(self.client.get(self.url).status_code, 200)

    def test_alterar(self):
        self.entrar_admin()
        resposta = self.client.patch(self.url, {'nome': 'Projeto alterado'})
        self.assertEqual(resposta.data['nome'], 'Projeto alterado')

    def test_dados_errados(self):
        self.entrar_admin()
        resposta = self.client.patch(self.url, {'previsao_termino': '2020-01-01'})
        self.assertEqual(resposta.status_code, 400)

    def test_excluir(self):
        self.entrar_admin()
        self.assertEqual(self.client.delete(self.url).status_code, 204)
        self.assertEqual(self.client.get(self.url).status_code, 404)


class ConsultaTest(APITestCase):
    def setUp(self):
        self.projeto = criar_projeto()
        # a tarefa é criada amanhã, que pode já ser outro ano
        self.ano = timezone.localtime(criar_tarefa(self.projeto).criacao).year

    def por_linguagem(self, inicio, fim, linguagem):
        return self.client.get('/api/projetos/por-linguagem/',
                               {'inicio': inicio, 'fim': fim, 'linguagem': linguagem})

    def test_por_linguagem(self):
        resposta = self.por_linguagem('2000-01-01', '2100-01-01', 'PYTHON')
        self.assertEqual(len(resposta.data), 1)

    def test_linguagem_errada(self):
        self.assertEqual(self.por_linguagem('2000-01-01', '2100-01-01', 'RUBY').status_code, 400)

    def test_datas_trocadas(self):
        self.assertEqual(self.por_linguagem('2100-01-01', '2000-01-01', 'PYTHON').status_code, 400)

    def test_tarefas_do_projeto(self):
        resposta = self.client.get(f'/api/projetos/{self.projeto.pk}/tarefas/')
        self.assertEqual(len(resposta.data), 1)

    def test_projeto_que_nao_existe(self):
        self.assertEqual(self.client.get('/api/projetos/99999/tarefas/').status_code, 404)

    def test_colaborador(self):
        resposta = self.client.get('/api/tarefas/colaborador/', {'responsavel': 'Ana Souza'})
        self.assertEqual(len(resposta.data), 1)

    def test_colaborador_vazio(self):
        resposta = self.client.get('/api/tarefas/colaborador/', {'responsavel': ''})
        self.assertEqual(resposta.status_code, 400)

    def test_so_get(self):
        self.assertEqual(self.client.post('/api/tarefas/colaborador/').status_code, 405)

    def test_relatorio(self):
        resposta = self.client.get('/api/relatorio/ano/', {'ano': self.ano})
        grupo = resposta.data['projetos'][0]['resumo']['tarefas_em_andamento']
        self.assertEqual((grupo['quantidade'], grupo['horas_estimadas']), (1, 10))

    def test_relatorio_vazio(self):
        self.assertEqual(self.client.get('/api/relatorio/ano/?ano=1990').data['projetos'], [])

    def test_relatorio_sem_ano(self):
        self.assertEqual(self.client.get('/api/relatorio/ano/').status_code, 400)
