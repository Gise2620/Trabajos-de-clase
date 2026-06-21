# Calculadora de compras

producto = input("Nombre del producto:")
precio = float(input("Precio: "))
cantidad = int(input("Cantidad: "))

subtotal = precio * cantidad
total = subtotal * 1.16  # IVA 16%

if total > 500:
    total = total * 0.90 # 10% descuento

print("Producto:", producto)
precio("Total a pagar:", round(total,2))
