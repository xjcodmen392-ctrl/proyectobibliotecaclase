from django.shortcuts import render
from .models import *
from django.http import HttpResponse

# Create your views here.
def principal(request):
    contexto = {
        'autores':Autor.objects.all(),
        'editoriales':Editorial.objects.all(),
        'libros':Libro.objects.all(),
        'perfiles':Perfil.objects.all(),
        'prestamos':Prestamo.objects.all(),
    }
    return render(request, 'catalogo/principal.html', contexto)

def libro(request, pk):
    libro = Libro.objects.get(pk=pk)
    return render(request, 'catalogo/libro.html', {'libro':libro})
    # return HttpResponse("El libro este responde")


def editorial(request, pk):
    return HttpResponse("La Editorial esta responde")
def perfil(request, pk):
    return HttpResponse("El Perfil este responde")
def prestamo(request, pk):
    return HttpResponse("El Préstamo este responde")
def autor(request, pk):
    return HttpResponse("El Autor este responde")