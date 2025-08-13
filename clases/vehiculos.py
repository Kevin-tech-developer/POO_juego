from abc import ABC, abstractmethod
import os #libreria para poder manejar el sistema de windows

class Vehiculo(ABC): #clase abstract
    def __init__(self, placa:str, anio:int, color:str):
        self.__placa= placa
        self.anio = anio
        self.color = color
        self.distancia = 0
        
    @property #getter
    def get_placa(self):
        return self.__placa
    
    @get_placa.setter#setter
    def set_placa(self, nueva_placa):
        self.__placa = nueva_placa
        return self.__placa
    
    #metodos abstractos
    @abstractmethod
    def recorrer_distancia(self, distancia):#metodo abstracto
        pass
    
    @abstractmethod
    def __str__(self):
        pass
    
    
class Carro(Vehiculo):#herencia
    def __init__(self, placa:str, anio:int, color:str, marca:str, piloto:str):
        super().__init__(placa, anio, color)
        self.marca = marca
        self.piloto = piloto
        
    def __str__(self):
        return f"hola, soy {self.piloto} y corro un carro {self.marca} de color {self.color} del año {self.anio}"
    
    def recorrer_distancia(self, distancia):
        self.distancia += distancia
        
class Moto(Vehiculo):
    def __init__(self, placa:str, anio:int, color:str, marca:str, piloto:str):
        super().__init__(placa, anio, color)
        self.marca = marca
        self.piloto = piloto
        
    def __str__(self):
        return f"hola, soy {self.piloto} y corro una moto {self.marca} de color {self.color} del año {self.anio}"
    
    def recorrer_distancia(self, distancia):
        self.distancia += distancia

#clase con metodo que implementa el patron de comportamiento factory      
class VehiculoFactory:
    @staticmethod
    def crear_vehiculo(tipo):#metodo  estatico: se puede llmar usando la clase sin afectar ningun atributo de la clase
        match tipo:#match: para evaluar la variable que se le pasa
            case "carro":
                placa = input("ingresa la placa de tu carro (Ej: ABC123): ").strip().upper()
                anio = input("ingresa el año de tu carro: ")
                color = input("ingresa el color de tu carro: ").title() #title: funcion que convierte la primera letra de cada palabra en mayuscula
                marca = input("ingresa la marca de tu carro: ").title()
                piloto = input("ingresa el nombre del piloto: ").title()
                os.system('cls' if os.name == 'nt' else 'clear')#linea para borrar la consola
                return Carro(placa, anio, color, marca, piloto) 
            
            case "moto":
                placa = input("ingresa la placa de tu moto (Ej: ABC123): ").strip().upper()
                anio = input("ingresa el año de tu moto: ")
                color = input("ingresa el color de tu moto: ").title()
                marca = input("ingresa la marca de tu moto: ").title()
                piloto = input("ingresa el nombre del piloto: ").title()
                os.system('cls' if os.name == 'nt' else 'clear')
                return Moto(placa, anio, color, marca, piloto)
                 