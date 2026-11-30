from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Emprestimo
from .serializers import EmprestimoSerializer


class EmprestimoViewSet(viewsets.ModelViewSet):
    queryset = Emprestimo.objects.all()
    serializer_class = EmprestimoSerializer

    def get_queryset(self):
        queryset = Emprestimo.objects.all()
        filtro_status = self.request.query_params.get('status')
        if filtro_status:
            queryset = queryset.filter(status=filtro_status.upper())
        return queryset

    @action(detail=False, methods=['get'])
    def ativos(self, request):
        emprestimos = Emprestimo.objects.filter(status='EMPRESTADO')
        serializer = self.get_serializer(emprestimos, many=True)
        return Response(serializer.data)