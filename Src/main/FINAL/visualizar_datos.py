import json

class Visualizar_datos:
    @staticmethod
    def visualizar_trenes(archivo):
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                print("\n=== Datos de los trenes ===")
                datos = json.load(f)
                for formacion in datos["formaciones"]:
                    print(f"ID: {formacion['identificacion']} | Tipo: {formacion['tipo']} | Capacidad: {formacion['capacidad_max']} kg | Cantidad de vagones: {formacion['cantdidad_vagones']}")
        except FileNotFoundError:
            print("No se encontro el archivo de trenes.")
        except Exception as e:
            print(f"Error al visualizar los trenes: {e}")

    @staticmethod
    def visualizar_paquetes(archivo):
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                print("\n=== Paquetes embalados ===")
                datos = json.load(f)
                for paquete in datos["paquetes"]:
                    print(f"Codigo: {paquete['codigo']} | Denominacion: {paquete['denominacion']} | Peso: {paquete['peso']} kg")
        except FileNotFoundError:
            print("No se encontro el archivo de paquetes.")
        except Exception as e:
            print(f"Error al visualizar los paquetes: {e}")

    @staticmethod
    def visualizar_paquetes_despachados(archivo):
        try:
            with open(archivo, "r", encoding="utf-8") as f:
                print("\n=== Paquetes despachados ===")
                datos = json.load(f)
                for paquete in datos["paquetes"]:
                    print(f"Codigo: {paquete['codigo']} | Denominacion: {paquete['denominacion']} | Peso: {paquete['peso']} kg")
        except FileNotFoundError:
            print("Todavia no existe el archivo de paquetes despachados.")
        except Exception as e:
            print(f"Error al visualizar los paquetes despachados: {e}")

    @staticmethod
    def guardar_formaciones(archivo, formaciones):
        try:
            with open(archivo, "w", encoding="utf-8") as f:
                json.dump({"trenes": formaciones},f,indent=4,ensure_ascii=False)
        except Exception as e:
            print(f"Error al guardar las formaciones: {e}")