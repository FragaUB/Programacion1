import json
import paquete_depachado as pd
import gestion_json as do_json

class Transporte:
    @staticmethod
    # Cargar datos de trenes:
    def cargar_datos_trenes():
        _lista_trenes = do_json.cargar_datos.cargar_datos_trenes()
        return _lista_trenes

    def pedir_informacion(_tipo_dato : str):
        try: 
            while True:
                _dato = input(f"Ingrese el valor para { _tipo_dato }: ")
                if _dato.strip() == "":
                    print("El valor no puede estar vacío. Por favor, ingrese un valor válido.")
                else:
                    return _dato
        except ValueError as e:
            print(f"Error al pedir información: {e}")
            return None
        except Exception as e:
            print(f"Error al pedir información: {e}")
            return None

    def crear_formacion() -> None:
        _tupla_informacion_tren = ("identificacion", "tipo", "capacidad_max")
        _listado_informacion_tren = ()
        for dato in _tupla_informacion_tren:
            dato = Transporte.pedir_informacion(dato)
            _listado_informacion_tren.append(dato)
        nuevo_tren = {
            "identificacion": _listado_informacion_tren[0],
            "tipo": _listado_informacion_tren[1],
            "capacidad_max": _listado_informacion_tren[2],
            "Paquetes": []
        }
        try:
            do_json.Visualizar_datos.guardar_formaciones(nuevo_tren)
        except Exception as e:
            print(f"Error al guardar la formación: {e}")
        return

    def modificar_formacion() -> None:
        try:
            _listado_trenes = Transporte.cargar_datos_trenes()
            if not _listado_trenes:
                print("No hay formaciones disponibles para modificar.")
                return
            print("\n=== Formaciones disponibles ===")
            do_json.Visualizar_datos.visualizar_trenes()
            identificacion = Transporte.pedir_informacion(
                "ID de la formación a modificar"
            )
            if not Transporte.verificar_existencia_id(identificacion):
                print("ID no encontrado.")
                return
            tren = _listado_trenes[identificacion]
            nuevo_tipo = Transporte.pedir_informacion("Nuevo tipo")
            while True:
                try:
                    nueva_capacidad = float(
                        Transporte.pedir_informacion("Nueva capacidad máxima")
                    )
                    if nueva_capacidad <= 0:
                        print("La capacidad debe ser mayor que cero.")
                        continue
                    break
                except ValueError:
                    print("Ingrese una capacidad numérica válida.")
            tren["tipo"] = nuevo_tipo
            tren["capacidad_max"] = nueva_capacidad
            Transporte.guardar_datos_trenes(_listado_trenes)
            print("Formación modificada exitosamente.")
        except Exception as e:
            print(f"Error al modificar la formación: {e}")

        return

    @staticmethod
    def eliminar_tren() -> None:
        try:
            trenes = Transporte.cargar_datos_trenes()
            if not trenes:
                print("No hay formaciones disponibles para eliminar.")
                return
            identificacion = Transporte.pedir_informacion(
                "ID de la formación a eliminar"
            )
            if not Transporte.verificar_existencia_id(identificacion):
                print("ID no encontrado.")
                return
            if Transporte.verificar_paquetes(identificacion):
                print(
                    "No se puede eliminar el tren porque tiene "
                    "paquetes asignados."
                )
                return
            confirmacion = input(
                f"¿Está seguro de eliminar el tren {identificacion}? Si/No: "
            ).strip().lower()
            if confirmacion == "si":
                del trenes[identificacion]
                Transporte.guardar_datos_trenes(trenes)
                print("Eliminación exitosa.")
            else:
                print("Operación cancelada.")
        except Exception as e:
            print(f"Error al eliminar el tren: {e}")

    @staticmethod
    def verificar_existencia_id(id_tren: str) -> bool:
        trenes = Transporte.cargar_datos_trenes()
        return id_tren in trenes

    # VERIFICAR PAQUETES
    @staticmethod
    def verificar_paquetes(id_tren: str) -> bool:
        trenes = Transporte.cargar_datos_trenes()
        if id_tren not in trenes:
            return False
        paquetes = trenes[id_tren]["Paquetes"]
        return len(paquetes) > 0
