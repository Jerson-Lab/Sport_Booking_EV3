
from rest_framework import viewsets

from .models import Cancha, Disciplina
from .serializers import CanchaSerializer, DisciplinaSerializer

from rest_framework.permissions import IsAuthenticated
# API para administrar las canchas
class CanchaViewSet(viewsets.ModelViewSet):

    queryset = Cancha.objects.filter(
        activa=True
    ).select_related("disciplina").order_by("nombre")

    serializer_class = CanchaSerializer
    permission_classes = [IsAuthenticated]

    def perform_destroy(self, instance):
        instance.activa = False
        instance.save(update_fields=["activa"])


# API para administrar las disciplinas
class DisciplinaViewSet(viewsets.ModelViewSet):

    queryset = Disciplina.objects.all().order_by("nombre")

    serializer_class = DisciplinaSerializer
    permission_classes = [IsAuthenticated]
