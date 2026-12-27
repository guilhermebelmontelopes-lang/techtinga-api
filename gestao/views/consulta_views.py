from django.core.exceptions import ValidationError
from rest_framework.decorators import api_view
from rest_framework.response import Response

from gestao.models import Projeto, Tarefa
from gestao.serializers import ProjetoSerializer, TarefaSerializer


def responder(consulta, serializer):
    # parâmetro errado vira 400 e projeto que não existe vira 404
    try:
        registros = consulta()
    except ValidationError as erro:
        return Response({'erro': ' '.join(erro.messages)}, status=400)
    except Projeto.DoesNotExist:
        return Response({'erro': 'Projeto não encontrado.'}, status=404)
    return Response(serializer(registros, many=True).data)


@api_view(['GET'])
def projetos_por_linguagem(request):
    parametros = request.query_params
    return responder(
        lambda: Projeto.objects.listar_projetos_linguagem(
            parametros.get('inicio'), parametros.get('fim'), parametros.get('linguagem')),
        ProjetoSerializer)


@api_view(['GET'])
def tarefas_do_projeto(request, pk):
    return responder(lambda: Tarefa.objects.listar_tarefas_projeto(pk), TarefaSerializer)


@api_view(['GET'])
def tarefas_do_colaborador(request):
    return responder(
        lambda: Tarefa.objects.listar_tarefas_colaborador(
            request.query_params.get('responsavel')),
        TarefaSerializer)
