from django.db import models

class cliente(models.Model):
    nombre = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    telefono = models.CharField(max_length=50)
    email = models.EmailField(max_length=254)

    def getNombreCompleto(self):        
        return self.nombre + " " + self.apellido

class vehiculo(models.Model):
    cliente = models.ForeignKey(cliente, on_delete=models.CASCADE)
    patente = models.CharField(max_length=10, unique=True)
    marca = models.CharField(max_length=20)
    modelo = models.CharField(max_length=20)
    anio = models.IntegerField(max_length=4)

    def getDescripcion(self):
        return self.patente + " " + self.marca + " " + self.modelo + " " + self.anio

class Servicio(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(max_length=200)
    precio = models.IntegerField()

    def getinfoServicio(self):
        return self.precio

class OrdenReparacion(models.Model):
    vehiculo = models.ForeignKey(vehiculo, on_delete=models.CASCADE)
    fecha_ingreso = models.DateField()
    fecha_salida = models.DateField()
    estado = models.CharField(choices=[('Ingresado', 'ingresado'), ('En progreso', 'en_progreso'), ('Finalizado', 'finalizado')], max_length=20)
    monto_total = models.IntegerField()
    servicio = models.ManyToManyField(Servicio)

    def calcularTotal(self):
        return self.monto_total
