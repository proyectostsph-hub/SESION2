"""Sesión 3. Completa las funciones y añade un menú en main()."""

import math

def deg_a_rad(grados: float) -> float:
    #raise NotImplementedError("completa deg_a_rad")
    rads = grados * (math.pi/180)
    return rads

def mm_a_pulg(mm: float) -> float:
    #raise NotImplementedError("completa mm_a_pulg")
    pulgs= mm/(25.4)
    return pulgs


def clasificar(valor: float, bajo: float = 20, alto: float = 30) -> str:
   #raise NotImplementedError("completa clasificar")
   if valor<bajo:
       texto ="baja"
   elif valor <=alto:
       texto ="normal"
   else:
       texto ="alta"
   return texto

def fizzbuzz(n: int) -> str:
    #raise NotImplementedError("completa fizzbuzz")
    if n%15==0:
        texto="FizzBuzz"
    elif n%3==0:
        texto="Fizz"
    elif n%5==0:
        texto="Buzz"
    else:
        texto=str(n)
    return texto


def main() ->None:
    print("\n------------SESION 3------------\n")
    #Menu
    print("""Menu de opciones:
    A - grados a radianes
    B - mm a pulgadas
    C - Clasificar baja/normal/alta
    D FizzBuzz (del 1 al 30)""")
    opcion = input ("Ingrese su opcion: A, B, C o D: ").strip().upper()
    if opcion == "A":
        try:
         angulo =float(input("Ingrese su angulo: "))
        except ValueError:
            print("Eso no es un número")
            return

        rads=deg_a_rad(angulo)
        print(f"{angulo:.2f}° en radianes son {rads:.2f} rads")
    elif opcion =="B":
        try:
            mm =float(input("Ingrese su medida en mm: "))
        except ValueError:
            print("Eso no es un número")
            return
        pulgs=mm_a_pulg(mm)
        print(f"{mm:.2f} mm en pulgadas son {pulgs:.2f} in")
    elif opcion =="C":
        try:
            lectura =float(input("Ingrese el valor de la lectura: "))
        except ValueError:
            print("Eso no es un número")
            return
        rango = clasificar(lectura)
        print(f"La lectura {lectura:.2f} es una lectura {rango}")
    elif opcion =="D":
        print("Se imprimiran los numeros del 1 al 30 indicando FizzBuzz:")
        for i in range(1,31):
            
            tipo = fizzbuzz(i)
            if tipo ==None:
                print(i)
            else:
                print(i," -> ",tipo)

    else: print("Opcion ingresada no es valida")
if __name__ =="__main__":
    main()

