import copy

from django.core.exceptions import ValidationError
from rest_framework import serializers

from gestao.models import Projeto


class CampoAtivo(serializers.BooleanField):
    # sem isso, um formulário sem o campo criaria o projeto como inativo
    default_empty_html = serializers.empty


class ProjetoSerializer(serializers.ModelSerializer):
    ativo = CampoAtivo(required=False)

    class Meta:
        model = Projeto
        fields = '__all__'

    def validate(self, dados):
        # roda as regras do model numa cópia, para responder 400 e não 500
        projeto = copy.copy(self.instance) if self.instance else Projeto()
        for campo, valor in dados.items():
            setattr(projeto, campo, valor)
        try:
            projeto.full_clean()
        except ValidationError as erro:
            raise serializers.ValidationError(serializers.as_serializer_error(erro))
        return dados
