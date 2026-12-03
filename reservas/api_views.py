
from rest_framework import viewsets

from .models import Cancha, Disciplina
from .serializers import CanchaSerializer, DisciplinaSerializer


# API para administrar las canchas
class CanchaViewSet(viewsets.ModelViewSet):

    queryset = Cancha.objects.filter(
        activa=True
    ).select_related("disciplina").order_by("nombre")

    serializer_class = CanchaSerializer


    def perform_destroy(self, instance):
        instance.activa = False
        instance.save(update_fields=["activa"])


# API para administrar las disciplinas
class DisciplinaViewSet(viewsets.ModelViewSet):

    queryset = Disciplina.objects.all().order_by("nombre")

    serializer_class = DisciplinaSerializer
