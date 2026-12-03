from django.contrib import admin

from.models import Disciplina, Cancha, Perfil


admin.site.site_header = "Administración de SportBooking"
admin.site.site_title = "SportBooking | Administración"
admin.site.index_title = "Bienvenido al panel de gestión de SportBooking"


@admin.register (Disciplina)
class DisciplinaAdmin(admin.ModelAdmin):
    list_display =(
        'nombre',
        'slug',
        'descripcion',
    )

    search_fields = (
        'nombre',
        'slug',
        'descripcion',
    )

    prepopulated_fields = {
        'slug': ('nombre',),
    }

    ordering = ('nombre',)

@admin.register(Cancha)
class CanchaAdmin(admin.ModelAdmin):
    list_display = (
        'codigo',
        'nombre',
        'disciplina',
        'tarifa_hora',
        'estado',
        'activa',
    )

    list_display_links = ('nombre',)

    list_filter = (
        'disciplina',
        'estado',
        'activa',
    )

    search_fields = (
        'codigo',
        'nombre',
        'descripcion',
        'disciplina__nombre',
    )

    list_editable = (
        'tarifa_hora',
        'estado',
        'activa',
    )
    readonly_fields = (
        'creado_en',
        'actualizado_en',
    )

    fieldsets = (
        ('Información general', 
         {
            'fields': (
                'codigo',
                'nombre',
                'disciplina',
                'descripcion',
            )
        }),
        ('Tarifas y capacidad', {
            'fields': (
                'tarifa_hora',
                'capacidad',
            )
        }),
        ('Estado de la cancha', {
            'fields': (
                'estado',
                'activa',
            )
        }),
        ('Imagen de la cancha',{
            'fields': (
                'imagen',
            )
        }),
        ('Información de registros', {
            'fields': (
                'creado_en',
                'actualizado_en',
            )
        })
    )
    list_select_related = ('disciplina',)

    ordering = ('nombre',)

    list_per_page = 10

@admin.register(Perfil)
class PerfilAdmin(admin.ModelAdmin):

    list_display = (
        "usuario",
        "rut",
        "telefono",
        "rol",
    )

    list_filter = (
        "rol",
    )

    search_fields = (
        "usuario__username",
        "rut",
        "telefono",
    )

    ordering = (
        "usuario__username",
    )
