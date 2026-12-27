from rest_framework.decorators import api_view
from rest_framework.response import Response

from gestao.enumerations import Status
from gestao.models import Tarefa
from gestao.serializers.relatorio_serializer import TarefaRelatorioSerializer

# nome de cada grupo no JSON
GRUPOS = {
    'tarefas_pendentes': Status.PENDING,
    'tarefas_em_andamento': Status.DOING,
    'tarefas_concluidas': Status.DONE,
    'tarefas_bloqueadas': Status.BLOCKED,
    'tarefas_atrasadas': Status.DELAYED,
}


def montar_resumo(tarefas):
    resumo = {}
    for grupo, status in GRUPOS.items():
        do_grupo = [t for t in tarefas if t.status == status]
        resumo[grupo] = {
            'quantidade': len(do_grupo),
            'horas_estimadas': sum(t.estimativa_horas for t in do_grupo),
            'horas_registradas': sum(t.horas_registradas for t in do_grupo),
            'tarefas': TarefaRelatorioSerializer(do_grupo, many=True).data,
        }
    return resumo


@api_view(['GET'])
def relatorio_ano(request):
    texto = request.query_params.get('ano', '')
    if not (texto.isdecimal() and len(texto) == 4 and int(texto) > 0):
        return Response({'erro': 'Informe o ano com 4 números, por exemplo ?ano=2026.'},
                        status=400)
    ano = int(texto)

    # junta as tarefas de cada projeto
    por_projeto = {}
    for tarefa in Tarefa.objects.listar_tarefas_ano(ano):
        por_projeto.setdefault(tarefa.projeto, []).append(tarefa)

    projetos = []
    for projeto, tarefas in por_projeto.items():
        projetos.append({
            'nome': projeto.nome,
            'inicio': projeto.inicio.isoformat(),
            'previsao_termino': projeto.previsao_termino.isoformat(),
            'orcamento': str(projeto.orcamento),
            'resumo': montar_resumo(tarefas),
        })
    return Response({'ano': ano, 'projetos': projetos})
