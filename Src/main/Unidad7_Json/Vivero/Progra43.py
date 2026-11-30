import json
from pathlib import Path

try:
    from . import vivero_json
except ImportError:
    import vivero_json


def cargar_datos(ruta_archivo: str) -> dict:
    try:
        with open(ruta_archivo, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        print("No se encontró el archivo del vivero.")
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


def pedir_decimal(mensaje: str) -> float:
    try:
        return float(input(mensaje).strip())
    except ValueError:
        print("Error: debe ingresar un precio válido.")
        return -1.0


def ver_catalogo(ruta_archivo: str) -> None:
    datos = cargar_datos(ruta_archivo)

    if not datos:
        print("No hay plantas en el catálogo.")
        return

    for clave, planta in datos.items():
        print(
            f"{clave}: {planta['nombre']} - Precio=${planta['precio']:.2f} - "
            f"Días sin regar={planta['dias_sin_regar']} - "
            f"Frecuencia={planta['frecuencia_riego_dias']} días"
        )


def agregar_planta(ruta_archivo: str) -> None:
    datos = cargar_datos(ruta_archivo)
    clave = input("Ingrese el código del producto (ej: PLANTA_006): ").strip().upper()

    if clave in datos:
        print("Ya existe una planta con ese código.")
        return

    nombre = input("Ingrese el nombre de la planta: ").strip()
    if not nombre:
        print("El nombre no puede estar vacío.")
        return

    precio = pedir_decimal("Ingrese el precio: ")
    dias_sin_regar = pedir_entero("Ingrese los días sin regar: ")
    frecuencia_riego = pedir_entero("Ingrese la frecuencia de riego en días: ")

    if precio == -1.0:
        print("Planta no agregada.")
        return

    if dias_sin_regar == -1 or frecuencia_riego == -1:
        print("Planta no agregada. Los días deben ser números enteros.")
        return

    if precio < 0:
        print("El precio no puede ser negativo.")
        return

    if dias_sin_regar < 0:
        print("Los días sin regar no pueden ser negativos.")
        return

    if frecuencia_riego <= 0:
        print("La frecuencia de riego debe ser mayor que cero.")
        return

    datos[clave] = {
        "nombre": nombre,
        "precio": precio,
        "dias_sin_regar": dias_sin_regar,
        "frecuencia_riego_dias": frecuencia_riego,
    }
    guardar_datos(ruta_archivo, datos)
    print(f"Planta '{clave}' agregada correctamente.")


def regar_planta(ruta_archivo: str) -> None:
    datos = cargar_datos(ruta_archivo)
    clave = input("Ingrese el código de la planta a regar: ").strip().upper()

    if clave not in datos:
        print("No existe una planta con ese código.")
        return

    datos[clave]["dias_sin_regar"] = 0
    guardar_datos(ruta_archivo, datos)
    print(f"Planta '{clave}' regada. Días sin regar: 0.")


def eliminar_planta(ruta_archivo: str) -> None:
    datos = cargar_datos(ruta_archivo)
    clave = input("Ingrese el código de la planta a eliminar: ").strip().upper()

    if clave not in datos:
        print("No existe una planta con ese código.")
        return

    del datos[clave]
    guardar_datos(ruta_archivo, datos)
    print(f"Planta '{clave}' eliminada correctamente.")


def main() -> None:
    archivo = "vivero.json"
    if not Path(archivo).exists():
        vivero_json.guardar_catalogo_inicial_json(archivo)

    opcion = ""
    while opcion != "5":
        print("\n=== CRUD GESTIÓN DE VIVERO (JSON) ===")
        print("1. Ver catálogo completo")
        print("2. Agregar nueva planta")
        print("3. Regar planta (Resetear días sin regar a 0)")
        print("4. Eliminar planta")
        print("5. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            ver_catalogo(archivo)
        elif opcion == "2":
            agregar_planta(archivo)
        elif opcion == "3":
            regar_planta(archivo)
        elif opcion == "4":
            eliminar_planta(archivo)
        elif opcion == "5":
            print("Saliendo...")
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
