from rest_framework import serializers

from .models import Cancha, Disciplina

#Serializer para la clase Disciplina
class DisciplinaSerializer(serializers.ModelSerializer):

    class Meta:
        model = Disciplina

        fields = [
            'id',
            'nombre',
            'slug',
            'descripcion',
            'icono',
        ]

#Serializer para la clase Cancha
class CanchaSerializer(serializers.ModelSerializer):

    disciplina_nombre = serializers.CharField(
        source='disciplina.nombre', 
        read_only=True
        )
    class Meta:
        model = Cancha

        fields = [
            'id',
            'codigo',
            'nombre',
            'disciplina_nombre',
            'disciplina',
            'descripcion',
            'tarifa_hora',
            'capacidad',
            'estado',
            'imagen',
            'activa',
            'creado_en',
            'actualizado_en',
        ]
        read_only_fields = [
            "id",
            "creado_en",
            "actualizado_en",
        ]
