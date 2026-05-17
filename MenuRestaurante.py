


menu = [
["Plato fuerte","Hamburguesa, carne de res",25800 ],
["Entradas","Papas fritas",5000],
["Bebidas","Agua, jugo natural",2000],
["Plato fuerte","Pollo a la plancha",22000],
["Entradas","Ensalada",6000],
["Bebidas","Refresco",3000],
["Plato fuerte","Pasta con salsa de tomate",24000],

]

def obtenerValorPlato(menu):
    menuDescuento = []
    for plato in menu:  
        
        categoria = plato[0]
        nombre = plato[1]
        precioBase = plato[2]
        
        # Validamos si aplica el descuento
        if categoria == "Plato fuerte" and precioBase > 25000:
            # Calculamos el descuento del 15%
            descuento = precioBase * 0.15
            precioDescuento = precioBase - descuento
            # Lo convertimos a float
            nuevo_precio = float(precioDescuento) 
        else:
            # Si no cumple las condiciones, el precio sigue siendo el precio base
            nuevo_precio = precioBase
        
        # Creamos la nueva fila incluyendo el precio final
        nueva_fila = [categoria, nombre, precioBase, nuevo_precio]
        
        # Agregamos la fila a nuestra nueva matriz menuDescuento
        menuDescuento.append(nueva_fila)     
    
    #Imprime las filas de la nueva matriz menuDescuento
    for fila in menuDescuento:
        print(fila)

obtenerValorPlato(menu)

