import json
from menu import ARCHIVO_DATOS_PAQUETES_DESPACHADOS as archivo

class PaqueteDespachado:
    def __init__(self, paquete, tren):
        self.codigo = paquete.codigo
        self.denominacion = paquete.denominacion
        self.peso = paquete.peso
        self.precio = tren.calcular_costo(paquete)

        self.identificacion_tren = tren.identificacion
        self.tipo_tren = tren.tipo

    def convertir_a_diccionario(self):
        return {
            "codigo": self.codigo,
            "denominacion": self.denominacion,
            "peso": self.peso,
            "precio": self.precio,
            "tren": self.identificacion_tren,
            "tipo_tren": self.tipo_tren,
            "vagon": self.numero_vagon
        }

    def cargar_paquete_json(paquete_despachado):
        try:
            with open(archivo, "w", encoding="utf-8") as f:
                json.dump(paquete_despachado, f, indent=4, ensure_ascii=False)
        except Exception as e:
            print(f"Error al guardar el paquete despachado en el archivo: {e}")