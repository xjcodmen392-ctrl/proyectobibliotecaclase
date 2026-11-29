from .models import Editorial, Autor, Libro, Participacion
from datetime import date

def ejecutar_crud():
    editorial1 = Editorial.objects.create(
        nombre = "Ediciones Horizonte Digital",
        email = "contacto@horizontedigital.es",
        sitio_web = "https://www.horizontedigital.es"
    )
    autor1 = Autor.objects.create(
        nombre = "Gabriel",
        apellidos = "Matínez López",
        nacionalidad = "España",
        fecha_nacimiento = date(1985, 5, 10),
    )
    autor2 = Autor.objects.create(
        nombre = "Daniel",
        apellidos = "Gutiérrez Salas",
        nacionalidad = "Portugal",
        fecha_nacimiento = date(1990, 3, 9),
    )

    libro1 = Libro.objects.create(
        titulo="Introducción al Desarrollo Web",
        isbn = 100001,
        precio = 29.99,
        disponible = True,
        fecha_publicacion = date(2023, 5, 10),
        editorial = editorial1,
    )
    libro2 = Libro.objects.create(
        titulo="Bases de Datos Relacionales",
        isbn = 100002,
        precio = 20.50,
        disponible = True,
        fecha_publicacion = date(2020, 4, 11),
        editorial = editorial1,
    )
    libro3 = Libro.objects.create(
        titulo="Programación Backend con Django",
        isbn = 100003,
        precio = 34.99,
        disponible = True,
        fecha_publicacion = date(2026, 7, 7),
        editorial = editorial1,
    )

    participacion1 = Participacion.objects.create(
        libro=libro1,
        autor=autor1,
        funcion="PRI"
    )

    participacion2 = Participacion.objects.create(
        libro=libro2,
        autor=autor1,
        funcion="PRI"
    )

    participacion3 = Participacion.objects.create(
        libro=libro2,
        autor=autor2,
        funcion="COA"
    )

    participacion4 = Participacion.objects.create(
        libro=libro3,
        autor=autor2,
        funcion="PRI"
    )