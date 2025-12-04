
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Producto(models.Model):
    UNIDADES_MEDIDA = [
        ('kg', 'Kilogramos'),
        ('g', 'Gramos'),
        ('l', 'Litros'),
        ('unidad', 'Unidad'),
    ]
    
    id_producto = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0) 
    foto = models.ImageField(upload_to='productos/', null=True, blank=True)
    descripcion = models.TextField()
    unidad_medida = models.CharField(max_length=10, choices=UNIDADES_MEDIDA)
    disponible = models.BooleanField(default=True)  # Nuevo campo
    
    def __str__(self):
        return self.nombre

class Pastelero(models.Model):
    id_empleado = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    telefono = models.CharField(max_length=15)
    puesto = models.CharField(max_length=50)
    email = models.EmailField()
    salario = models.DecimalField(max_digits=10, decimal_places=2)
    activo = models.BooleanField(default=True)
    foto = models.ImageField(upload_to='pasteleros/', null=True, blank=True)
    
    def __str__(self):
        return self.nombre

class Usuario(models.Model):
    id_usuario = models.AutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    nombre = models.CharField(max_length=100)
    apellidos = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField()
    correo = models.EmailField()
    numero_telefonico = models.CharField(max_length=15)
    direccion = models.TextField()
    
    def __str__(self):
        return f"{self.nombre} {self.apellidos}"

class Orden(models.Model):
    FORMA_PAGO_CHOICES = [
        ('efectivo', 'Efectivo'),
        ('tarjeta', 'Tarjeta'),
        ('transferencia', 'Transferencia'),
    ]
    
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente'),
        ('confirmado', 'Confirmado'),
        ('preparacion', 'En preparación'),
        ('listo', 'Listo para entrega'),
        ('entregado', 'Entregado'),
        ('cancelado', 'Cancelado'),
    ]
    
    id_orden = models.AutoField(primary_key=True)
    id_usuario = models.ForeignKey('Usuario', on_delete=models.CASCADE, related_name='ordenes')  # Agregado related_name
    fecha_pedido = models.DateTimeField(auto_now_add=True)
    fecha_entrega = models.DateField()
    forma_pago = models.CharField(max_length=20, choices=FORMA_PAGO_CHOICES)
    total = models.DecimalField(max_digits=10, decimal_places=2)
    direccion = models.TextField()
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente')
    notas = models.TextField(blank=True, null=True)  # Nuevo campo para notas adicionales
    fecha_entrega_real = models.DateTimeField(null=True, blank=True)  # Nuevo campo para fecha real de entrega
    
    def __str__(self):
        return f"Orden #{self.id_orden} - {self.id_usuario.nombre}"
    
    class Meta:
        ordering = ['-fecha_pedido']  # Ordenar por fecha más reciente primero

class DetallePedido(models.Model):
    id_detalle = models.AutoField(primary_key=True)
    id_orden = models.ForeignKey(Orden, on_delete=models.CASCADE, related_name='detalles')  # Agregado related_name
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE)
    cantidad = models.IntegerField()
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)  # Nuevo campo
    subtotal = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"Detalle {self.id_detalle} - Orden {self.id_orden.id_orden}"
    
    def save(self, *args, **kwargs):
        # Si no se especifica precio_unitario, usar el precio del producto
        if not self.precio_unitario:
            self.precio_unitario = self.producto.precio
        # Calcular subtotal automáticamente
        self.subtotal = self.cantidad * self.precio_unitario
        super().save(*args, **kwargs)
        