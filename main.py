#Refeenciar a la clase
from clases.herencia1.taxi import Taxi

def main():
    #crear el objeto de la clase
    #y pasarle los valores como parámetro
    coche = Taxi("123-GTO","Versa",1000,"123-a")
    print(coche)
    coche.encender()
    coche.subirPasajeros()
    coche.acelerar()
    coche.frenar()
    coche.cobrarcuotas()
    
if __name__=="__main__":
    main()
    