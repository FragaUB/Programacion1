import json


def guardar_catalogo_inicial_json(ruta_archivo: str = "vivero.json") -> None:
    catalogo = {
        "PLANTA_001": {
            "nombre": "Albahaca",
            "precio": 1200.0,
            "dias_sin_regar": 3,
            "frecuencia_riego_dias": 2,
        },
        "PLANTA_002": {
            "nombre": "Menta",
            "precio": 1500.0,
            "dias_sin_regar": 1,
            "frecuencia_riego_dias": 2,
        },
        "PLANTA_003": {
            "nombre": "Lavanda",
            "precio": 2800.0,
            "dias_sin_regar": 5,
            "frecuencia_riego_dias": 4,
        },
        "PLANTA_004": {
            "nombre": "Romero",
            "precio": 2100.0,
            "dias_sin_regar": 2,
            "frecuencia_riego_dias": 5,
        },
        "PLANTA_005": {
            "nombre": "Manzanilla",
            "precio": 1100.0,
            "dias_sin_regar": 4,
            "frecuencia_riego_dias": 3,
        },
    }

    with open(ruta_archivo, "w", encoding="utf-8") as archivo:
        json.dump(catalogo, archivo, indent=4)

    print(f"[vivero_json.py] Archivo '{ruta_archivo}' generado con éxito.\n")
