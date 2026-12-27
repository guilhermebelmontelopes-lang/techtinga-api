from rest_framework import serializers

from gestao.models import Tarefa

# mesmo formato de data do techtinga.json
FORMATO = '%Y-%m-%dT%H:%M:%S'


class TarefaRelatorioSerializer(serializers.ModelSerializer):
    criacao = serializers.DateTimeField(format=FORMATO)
    conclusao = serializers.DateTimeField(format=FORMATO)

    class Meta:
        model = Tarefa
        fields = ['titulo', 'linguagem', 'estimativa_horas', 'horas_registradas',
                  'status', 'responsavel', 'criacao', 'conclusao']
