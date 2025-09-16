import random

def simulacion_tienda():
    total_clientes = 0

    print("Simulación: Llegada de clientes en 30 minutos")
    print("--------------------------------------------")

    # Simulamos 6 intervalos de 5 minutos (30 minutos en total)
    for i in range(1, 7):
        # Clientes que llegan en este intervalo (entre 0 y 2)
        clientes = random.randint(0, 2)
        total_clientes += clientes

        print(f"Minuto {i * 5}: llegaron {clientes} clientes")

    print("--------------------------------------------")
    print(f"Total de clientes en 30 minutos: {total_clientes}")

# Ejecutar la simulación
simulacion_tienda()
