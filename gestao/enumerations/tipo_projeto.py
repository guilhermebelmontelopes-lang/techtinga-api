from django.db import models


# Tipos de projeto aceitos (o primeiro texto vai para o banco, o segundo aparece na tela)
class TipoProjeto(models.TextChoices):
    WEB = 'WEB', 'Desenvolvimento Web'
    MOBILE = 'MOBILE', 'Aplicativo de Celular'
    DESKTOP = 'DESKTOP', 'Aplicação Desktop'
    API = 'API', 'Web Services/API'
    LIBRARY = 'LIBRARY', 'Biblioteca/SDK'
    DATA_SCIENCE = 'DATA_SCIENCE', 'Projeto de Ciência de Dados'
    AI = 'AI', 'Inteligência Artificial'
