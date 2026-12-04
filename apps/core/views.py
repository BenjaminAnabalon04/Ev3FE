from django.http import JsonResponse
from django.shortcuts import render

from apps.catalogo.models import Libro


def health(request):
    """Endpoint simple para health checks de la plataforma."""
    return JsonResponse({"status": "ok"})


def inicio(request):
    libros_destacados = list(
        Libro.objects.filter(
            activo=True,
            destacado=True,
            genero__activo=True,
        )
        .select_related("genero")
        .order_by("-fecha_creacion")[:3]
    )

    return render(
        request,
        "core/inicio.html",
        {"libros_destacados": libros_destacados},
    )
