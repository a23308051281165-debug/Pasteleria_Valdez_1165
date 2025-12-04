from django.contrib import admin
from .models import Producto, Pastelero, Usuario, Orden, DetallePedido

@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    list_display = ['id_producto', 'nombre', 'precio', 'stock', 'unidad_medida']
    list_filter = ['unidad_medida']
    search_fields = ['nombre']

@admin.register(Pastelero)
class PasteleroAdmin(admin.ModelAdmin):
    list_display = ['id_empleado', 'nombre', 'puesto', 'email', 'salario', 'activo']
    list_filter = ['puesto', 'activo']
    search_fields = ['nombre']

@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ['id_usuario', 'nombre', 'apellidos', 'correo', 'numero_telefonico']
    search_fields = ['nombre', 'apellidos', 'correo']

@admin.register(Orden)
class OrdenAdmin(admin.ModelAdmin):
    list_display = ['id_orden', 'id_usuario', 'fecha_pedido', 'fecha_entrega', 'forma_pago', 'total']
    list_filter = ['forma_pago', 'fecha_pedido']
    search_fields = ['id_usuario__nombre']

@admin.register(DetallePedido)
class DetallePedidoAdmin(admin.ModelAdmin):
    list_display = ['id_detalle', 'id_orden', 'producto', 'cantidad', 'subtotal']
    search_fields = ['producto__nombre']