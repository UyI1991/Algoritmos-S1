precio = float(input("Ingrese el precio del videojuego: "))
vip = input("¿Es un cliente VIP? (S/N): ").lower()

precio_total = precio

if precio >= 500:
    precio_total = precio_total * 0.90

if vip == "si":
    precio_total = precio_total * 0.85

print(f"El precio del videojuego es:       Q {precio:.2f}")
print("El descuento es de:                 Q {:.2f}".format(precio - precio_total))
print(f"El precio total a pagar es:        Q {precio_total:.2f}")
