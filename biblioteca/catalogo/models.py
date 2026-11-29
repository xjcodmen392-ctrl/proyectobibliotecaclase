from django.db import models
from django.db.models import Q, CheckConstraint
from django.conf import settings

# Create your models here.
class Autor(models.Model):
    nombre = models.CharField(max_length=200)
    apellidos = models.CharField(max_length=200)
    nacionalidad = models.CharField(max_length=200, blank=True, null=True)
    fecha_nacimiento = models.DateField()

    def __str__(self):
        return f"{self.pk} - {self.nombre} {self.apellidos}"

class Participacion(models.Model):
    class Funcion(models.TextChoices):
        PRINCIPAL = "PRI", "Autor principal"
        COAUTOR = "COA", "Coautor"
        COLABORADOR = "COL", "Colaborador"
    
    libro = models.ForeignKey(
        "Libro",
        related_name="participaciones",
        on_delete=models.PROTECT,
    )
    autor = models.ForeignKey(
        "Autor",
        on_delete=models.PROTECT,
        related_name="participaciones",
    )

    funcion = models.CharField(
        max_length=3,
        choices=Funcion.choices,
        default=Funcion.PRINCIPAL,
    )

    fecha_incorporacion = models.DateField(null=True, blank=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["libro","autor"],
                name="partipicacion_unica_libro_autor"
            )
        ]

    def __str__(self):
        return f"({self.pk}) | Autor: {self.autor} | Libro: {self.libro}"

class Editorial(models.Model):
    nombre = models.CharField(max_length=200)
    email = models.EmailField()
    sitio_web = models.URLField()

    def __str__(self):
        return f"{self.pk} - {self.nombre}"

class Libro(models.Model):
    titulo = models.CharField(max_length=200)
    isbn = models.PositiveIntegerField(unique=True)
    precio = models.DecimalField(max_digits=5, decimal_places=2)
    disponible = models.BooleanField(default=True)
    fecha_publicacion = models.DateField()
    
    editorial = models.ForeignKey(
        "Editorial",
        on_delete=models.PROTECT,
        related_name="libros",
    )

    autores = models.ManyToManyField(
        "Autor",
        through="Participacion",
        related_name="libros",
        blank=True,
    )

    class Meta:
        constraints = [
            CheckConstraint(
                name="precio_positivo",
                condition=Q(precio__gte=0),
            )
        ]

    def __str__(self):
        return f"{self.pk} - {self.titulo} - {self.isbn}"

class Perfil(models.Model):
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="perfil",
    )
    telefono = models.PositiveIntegerField()
    observaciones = models.TextField(blank=True)

    def __str__(self):
        return f"{self.pk} - {self.usuario}"

class Prestamo(models.Model):
    libro = models.ForeignKey(
        "Libro",
        on_delete=models.CASCADE,
        related_name="prestamos",
    )

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="prestamos_biblioteca"
    )

    fecha_prestamo = models.DateField(auto_now_add=True)
    fecha_devolucion = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.pk} | {self.libro} | {self.usuario}"

