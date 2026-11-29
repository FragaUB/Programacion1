import gestion_json as _gjson

class paquete_despachado:
    def cargar_trenes():
        return _gjson.cargar_datos.cargar_datos_trenes()

    def cargar_paquetes():
        return _gjson.cargar_datos.cargar_datos_paquetes()

    