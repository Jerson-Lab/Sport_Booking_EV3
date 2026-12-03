
from rest_framework import viewsets

from .models import Cancha, Disciplina
from .serializers import CanchaSerializer, DisciplinaSerializer


# API para administrar las canchas
class CanchaViewSet(viewsets.ModelViewSet):
    queryset = Cancha.objects.select_related("disciplina").filter(activa=True).order_by("nombre")
    serializer_class = CanchaSerializer

    def perform_destroy(self, instance):
        instance.activa = False
        instance.save()


# API para administrar las disciplinas
class DisciplinaViewSet(viewsets.ModelViewSet):

    queryset = Disciplina.objects.all().order_by("nombre")

    serializer_class = DisciplinaSerializer
