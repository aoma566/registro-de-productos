"""
Modelo Producto
Representa un producto con nombre, precio y disponibilidad.
"""

from dataclasses import dataclass

@dataclass
class Producto:
    nombre: str
    precio: float
    disponible: bool

    def __str__(self) -> str:
        estado = "Disponible" if self.disponible else "No disponible"
        return f"{self.nombre} - ${self.precio:.2f} ({estado})"
