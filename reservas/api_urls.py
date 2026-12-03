
from django.urls import include, path
from rest_framework.routers import DefaultRouter

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .api_views import CanchaViewSet, DisciplinaViewSet


# Crear el enrutador de la API
router = DefaultRouter()

# Registrar las vistas
router.register(
    "canchas",
    CanchaViewSet,
    basename="api-cancha"
)

router.register(
    "disciplinas",
    DisciplinaViewSet,
    basename="api-disciplina"
)


urlpatterns = [
    path("", include(router.urls)),

    path(
        "token/",
        TokenObtainPairView.as_view(),
        name="token_obtain_pair"
    ),

    path(
        "token/refresh/",
        TokenRefreshView.as_view(),
        name="token_refresh"
    ),
]
