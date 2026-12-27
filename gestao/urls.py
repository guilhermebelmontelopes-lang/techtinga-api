from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import SimpleRouter

from gestao import views

rotas = SimpleRouter()
rotas.register('projetos', views.ProjetoViewSet)

urlpatterns = [
    path('token/', obtain_auth_token),
    # as consultas vêm antes do CRUD para não serem confundidas com um id
    path('projetos/por-linguagem/', views.projetos_por_linguagem),
    path('projetos/<int:pk>/tarefas/', views.tarefas_do_projeto),
    path('tarefas/colaborador/', views.tarefas_do_colaborador),
    path('relatorio/ano/', views.relatorio_ano),
] + rotas.urls
