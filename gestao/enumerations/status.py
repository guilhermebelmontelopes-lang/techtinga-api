from django.db import models


# Situações possíveis de uma tarefa
class Status(models.TextChoices):
    PENDING = 'PENDING', 'Pendente'
    DOING = 'DOING', 'Em andamento'
    DONE = 'DONE', 'Concluído'
    BLOCKED = 'BLOCKED', 'Bloqueado'
    DELAYED = 'DELAYED', 'Atrasado'
