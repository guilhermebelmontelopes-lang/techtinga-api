from django.contrib import admin

from gestao.models import Projeto, Tarefa

# Cadastra os models para aparecerem em /admin/
admin.site.register(Projeto)
admin.site.register(Tarefa)
