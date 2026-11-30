import json
from pathlib import Path

import main.Unidad7_Json.Manzanas.manzanas_json as manzanas_json


def cargar_datos(ruta_archivo: str) -> dict:
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        print("No se encontró el archivo de cosecha.")
        return {}
    except json.JSONDecodeError:
        print("El archivo JSON contiene datos inválidos.")
        return {}


def guardar_datos(ruta_archivo: str, datos: dict) -> None:
    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4)


def pedir_entero(mensaje: str) -> int:
    try:
        return int(input(mensaje).strip())
    except ValueError:
        print("Error: debe ingresar un número entero.")
        return -1


def crear_registro(ruta_archivo: str) -> None:
    datos = cargar_datos(ruta_archivo)
    clave = input("Ingrese el ID del registro a crear (ej: REG_011): ").strip().upper()

    if clave in datos:
        print("Ya existe un registro con esa clave.")
        return

    id_arbol = pedir_entero("Ingrese el ID del árbol: ")
    mes = pedir_entero("Ingrese el mes (1-12): ")
    dia = pedir_entero("Ingrese el día: ")
    peso = pedir_entero("Ingrese el peso en gramos: ")

    if -1 in (id_arbol, mes, dia, peso):
        print("Registro no creado. Todos los datos deben ser números enteros.")
        return

    if id_arbol < 1:
        print("El ID del árbol debe ser mayor que cero.")
        return

    if not 1 <= mes <= 12:
        print("El mes debe estar entre 1 y 12.")
        return

    dias_mes = manzanas_json.obtener_dias_mes(mes)
    if not 1 <= dia <= dias_mes:
        print(f"El día debe estar entre 1 y {dias_mes} para ese mes.")
        return

    if peso < 0:
        print("El peso no puede ser negativo.")
        return

    datos[clave] = {
        "id_arbol": id_arbol,
        "mes": mes,
        "dia": dia,
        "peso": peso,
    }
    guardar_datos(ruta_archivo, datos)
    print(f"Registro '{clave}' agregado correctamente.")


def ver_registros(ruta_archivo: str) -> None:
    datos = cargar_datos(ruta_archivo)

    if not datos:
        print("No hay registros para mostrar.")
        return

    for clave, registro in datos.items():
        print(
            f"{clave}: ID árbol={registro['id_arbol']}, "
            f"mes={registro['mes']}, día={registro['dia']}, "
            f"peso={registro['peso']} g"
        )


def editar_peso_registro(ruta_archivo: str) -> None:
    datos = cargar_datos(ruta_archivo)
    clave = input("Ingrese el ID del registro a editar: ").strip().upper()

    if clave not in datos:
        print("No existe un registro con esa clave.")
        return

    nuevo_peso = pedir_entero("Ingrese el nuevo peso en gramos: ")
    if nuevo_peso == -1:
        print("El peso no fue actualizado.")
        return

    if nuevo_peso < 0:
        print("El peso no puede ser negativo.")
        return

    datos[clave]["peso"] = nuevo_peso
    guardar_datos(ruta_archivo, datos)
    print(f"Peso del registro '{clave}' actualizado correctamente.")


def eliminar_registro(ruta_archivo: str) -> None:
    datos = cargar_datos(ruta_archivo)
    clave = input("Ingrese el ID del registro a eliminar: ").strip().upper()

    if clave not in datos:
        print("No existe un registro con esa clave.")
        return

    del datos[clave]
    guardar_datos(ruta_archivo, datos)
    print(f"Registro '{clave}' eliminado correctamente.")


def main() -> None:
    archivo = "cosecha.json"
    if not Path(archivo).exists():
        manzanas_json.generar_cosecha_json(archivo, 10)
    opcion = ""

    while opcion != "5":
        print("\n=== CRUD COSECHA DE MANZANAS (JSON) ===")
        print("1. Ver todos los registros")
        print("2. Agregar nuevo registro")
        print("3. Editar peso de un registro")
        print("4. Eliminar registro")
        print("5. Salir")

        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            ver_registros(archivo)
        elif opcion == "2":
            crear_registro(archivo)
        elif opcion == "3":
            editar_peso_registro(archivo)
        elif opcion == "4":
            eliminar_registro(archivo)
        elif opcion == "5":
            print("Saliendo...")
        else:
            print("Opcion invalida.")


if __name__ == "__main__":
    main()
