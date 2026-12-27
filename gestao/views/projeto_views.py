from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import DjangoModelPermissions
from rest_framework.viewsets import ModelViewSet

from gestao.models import Projeto
from gestao.serializers import ProjetoSerializer


# CRUD completo: listar, criar, ver, alterar e excluir
class ProjetoViewSet(ModelViewSet):
    queryset = Projeto.objects.all().order_by('id')
    serializer_class = ProjetoSerializer
    authentication_classes = [TokenAuthentication]
    permission_classes = [DjangoModelPermissions]
