from clases.vehiculos import VehiculoFactory
from random import randint # libreria para poder ejecutar un codigo al azar
import time #libreria para poder dormir una parte del proceso

if __name__ == "__main__": #condicional ejecutable como script, que hace refencia si el ejecutable esta en este archivo
    num_jugadores = int(input("cuantos jugadores van a correr en esta carrera? (min:2 - max:5): "))
    print()
    
    jugadores = {} #diccionario
    
    for i in range(1, num_jugadores +1 ): #se le agrega el +1 ya que range no coge exactamente el ultimo valor
        jugadores[f"jugador{i}"] = None # se crea un elemto en el diccionario con un valor None
        
        print(f"=== jugador {i} ===")
        tipo = input("elige el tipo de vehiculo con el que quieres correr (carro, moto): ").lower()
        fabrica = VehiculoFactory #instacia de una clase
        
        jugadores[f"jugador{i}"] = fabrica.crear_vehiculo(tipo) #se le asigna el valor al objeto ya creado en el diccionario
        
    for k, v in jugadores.items(): #despues de creado se muestra lo que contiene el diccionario (jugadores)
        print(f"{k}: {v}")
        print()
    
    #variables dinamicas para el juego
    ganador = None
    carrera_terminada = False    
    
    while not carrera_terminada: 
        for jugador in jugadores.values():
            jugador.recorrer_distancia(randint(0,10))#randint: evalua un numero al azar entre los dos valores dados
            
            print(f"distancia recorrida por {jugador.piloto} -> {jugador.distancia}")
            time.sleep(1) #time.sleep(1): duerme el proceso por un segundo
            
            if jugador.distancia >= 100:#evalua el estado de cada jugador
                ganador = jugador
                carrera_terminada = True
                break  
        print("="*90)
    print(f"🏎️🏍️ el ganador de la carrera es {ganador.piloto} en su {ganador.marca} de color {ganador.color} 🏆")
        