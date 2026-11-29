class PaqueteDespachado:
    def __init__(self, paquete, tren, numero_vagon):
        self.codigo = paquete.codigo
        self.denominacion = paquete.denominacion
        self.peso = paquete.peso
        self.precio = tren.calcular_costo(paquete)

        self.identificacion_tren = tren.identificacion
        self.tipo_tren = tren.tipo
        self.numero_vagon = numero_vagon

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