import json

ARCHIVO_DATOS_TRENES = "Src\\main\\FINAL\\json\\trenes.json"
ARCHIVO_DATOS_PAQUETES = "Src\\main\\FINAL\\json\\paquetes.json"
ARCHIVO_DATOS_PAQUETES_DESPACHADOS = "Src\\main\\FINAL\\json\\paquetes_despachados.json"

class cargar_datos:
    @staticmethod
    def cargar_datos_trenes():
        try:
            with open(ARCHIVO_DATOS_TRENES, "r", encoding="utf-8") as f:
                print("\n=== Datos de los trenes ===")
                datos = json.load(f)
                return datos["trenes"]
        except FileNotFoundError:
            print("No se encontro el archivo de trenes.")
            return []

    def cargar_datos_paquetes():
        try:
            with open(ARCHIVO_DATOS_PAQUETES, "r", encoding="utf-8") as f:
                print("\n=== Paquetes embalados ===")
                datos = json.load(f)
                return datos["paquetes"]
        except FileNotFoundError:
            print("No se encontro el archivo de paquetes.")
            return []

    def cargar_datos_paquetes_despachados():
        try:
            with open(ARCHIVO_DATOS_PAQUETES_DESPACHADOS, "r", encoding="utf-8") as f:
                print("\n=== Paquetes despachados ===")
                datos = json.load(f)
                return datos["paquetes"]
        except FileNotFoundError:
            print("Todavia no existe el archivo de paquetes despachados.")
            return []

class Visualizar_datos:
    @staticmethod
    def visualizar_trenes():
        try:
            datos_trenes = cargar_datos.cargar_datos_trenes()
            if not datos_trenes:
                print("No hay trenes registrados.")
                return
            for identificacion, tren in datos_trenes.items():
                print(
                    f"ID: {identificacion} | "
                    f"Tipo: {tren['tipo']} | "
                    f"Capacidad: {tren['capacidad_max']} kg | "
                    f"Paquetes: {len(tren['Paquetes'])}"
                )
        except Exception as e:
            print(f"Error al visualizar los trenes: {e}")

    @staticmethod
    def visualizar_paquetes():
        try:
            datos_paquetes = cargar_datos.cargar_datos_paquetes()
            for paquete in datos_paquetes:
                print(
                    f"Codigo: {paquete} | "
                    f"Denominacion: {paquete['denominacion']} | "
                    f"Peso: {paquete['peso']} kg"
                )
        except Exception as e:
            print(f"Error al visualizar los paquetes: {e}")

    @staticmethod
    def visualizar_paquetes_despachados():
        try:
            datos_paquetes_despachados = cargar_datos.cargar_datos_paquetes_despachados()
            for paquete in datos_paquetes_despachados:
                print(
                    f"Codigo: {paquete['codigo']} | "
                    f"Denominacion: {paquete['denominacion']} | "
                    f"Peso: {paquete['peso']} kg"
                )
        except Exception as e:
            print(f"Error al visualizar los paquetes despachados: {e}")

    @staticmethod
    def guardar_formaciones(formaciones):
        try:
            with open(ARCHIVO_DATOS_TRENES, "w", encoding="utf-8") as f:
                json.dump(
                    {"trenes": formaciones},
                    f,
                    indent=4,
                    ensure_ascii=False
                )
        except Exception as e:
            print(f"Error al guardar las formaciones: {e}")
            raise