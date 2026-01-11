"""
Programa principal
Registra productos y muestra su información.
"""

from modelos.producto import Producto

def main():
    producto1 = Producto("Café", 1.40, True)
    producto2 = Producto("Té", 1.30, False)

    print("Lista de productos:")
    print(producto1)
    print(producto2)

if __name__ == "__main__":
    main()
