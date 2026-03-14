import pandas as pd
import json

productos=[
  {"producto": "Teclado Mecánico", "precio": 45.99, "cantidad": 12},
  {"producto": "Mouse Óptico", "precio": 15.50, "cantidad": 3},
  {"producto": "Monitor 24 Pulgadas", "precio": 180.00, "cantidad": 8},
  {"producto": "Cable HDMI 2m", "precio": 8.25, "cantidad": 25},
  {"producto": "Auriculares Gamer", "precio": 60.00, "cantidad": 4},
  {"producto": "Alfombrilla XL", "precio": 12.99, "cantidad": 15},
  {"producto": "Webcam HD", "precio": 35.00, "cantidad": 2},
  {"producto": "Adaptador USB-C", "precio": 10.00, "cantidad": 30},
  {"producto": "Disco Duro Externo 1TB", "precio": 55.00, "cantidad": 6},
  {"producto": "Memoria USB 64GB", "precio": 12.50, "cantidad": 40},
  {"producto": "Silla Ergonómica", "precio": 210.00, "cantidad": 3},
  {"producto": "Lámpara de Escritorio", "precio": 25.00, "cantidad": 10},
  {"producto": "Hub USB 3.0", "precio": 18.00, "cantidad": 7},
  {"producto": "Tarjeta SD 128GB", "precio": 22.00, "cantidad": 18},
  {"producto": "Altavoces Bluetooth", "precio": 40.00, "cantidad": 5},
  {"producto": "Micrófono Condensador", "precio": 85.00, "cantidad": 3},
  {"producto": "Teclado Inalámbrico", "precio": 30.00, "cantidad": 14},
  {"producto": "Mouse Pad Gel", "precio": 9.50, "cantidad": 22},
  {"producto": "Soporte para Laptop", "precio": 28.00, "cantidad": 9},
  {"producto": "Cable Ethernet 5m", "precio": 6.50, "cantidad": 50},
  {"producto": "Pasta Térmica", "precio": 7.00, "cantidad": 11},
  {"producto": "Ventilador PC 120mm", "precio": 12.00, "cantidad": 4},
  {"producto": "Batería Portátil", "precio": 32.00, "cantidad": 13},
  {"producto": "Cargador Universal", "precio": 20.00, "cantidad": 8},
  {"producto": "Limpiador de Pantallas", "precio": 5.00, "cantidad": 20},
  {"producto": "Protector de Teclado", "precio": 4.50, "cantidad": 1},
  {"producto": "Mochila para Laptop", "precio": 45.00, "cantidad": 10},
  {"producto": "Lector de Tarjetas", "precio": 14.00, "cantidad": 6},
  {"producto": "Router Wi-Fi 6", "precio": 120.00, "cantidad": 2},
  {"producto": "Repetidor de Señal", "precio": 25.00, "cantidad": 15},
  {"producto": "Cable DisplayPort", "precio": 11.00, "cantidad": 12},
  {"producto": "Convertidor VGA a HDMI", "precio": 15.00, "cantidad": 5},
  {"producto": "Gabinete Mid-Tower", "precio": 75.00, "cantidad": 7},
  {"producto": "Fuente de Poder 600W", "precio": 65.00, "cantidad": 4},
  {"producto": "Memoria RAM 8GB", "precio": 35.00, "cantidad": 20},
  {"producto": "SSD 500GB NVMe", "precio": 50.00, "cantidad": 11},
  {"producto": "Joystick Genérico", "precio": 18.50, "cantidad": 9},
  {"producto": "Pilas Recargables AA", "precio": 12.00, "cantidad": 30},
  {"producto": "Cámara de Seguridad", "precio": 48.00, "cantidad": 3},
  {"producto": "Organizador de Cables", "precio": 3.50, "cantidad": 100}
]
with open("prouductos.json","w",encoding="utf-8") as archivo:
    json.dump(productos,archivo,indent=4,ensure_ascii=False)
    
#  Valor total por producto
for producto in productos:
    total = producto["precio"] * producto["cantidad"]
    print(f"producto:{producto['producto']}, Total.${total:.2f}")

with open('productos.json','w',encoding='utf-8') as f:
    json.dump(productos,f,indent=4,ensure_ascii=False)

#  Valor total del inventario.
total_inventario = 0

for producto in productos:
    total = producto["precio"] * producto["cantidad"]
    total_inventario += total
    print(f"producto: {producto['producto']}, Total: ${total:.2f}")
print(f"\nValor total del inventario: ${total_inventario:.2f}")

# Filtrar productos con bajo stock (<5)
bajo_stock = []

for producto in productos:
    if producto["cantidad"] <= 5:
        bajo_stock.append(producto)

with open("bajo_stock.json", "w", encoding="utf-8") as archivo:
    json.dump(bajo_stock, archivo, indent=4, ensure_ascii=False)

print("Archivo bajo_stock.json creado correctamente")



