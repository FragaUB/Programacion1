import json
import os

ARCHIVO_ORDENE_DIR = "Src\\main\\FINALPROGRAMACION1\\Tambo\\ordeñe.json"

class carga_jons():
    @staticmethod
    def cargar_ordeñe() -> list:
        if not os.path.exists(ARCHIVO_ORDENE_DIR):  #Aconsejado por la IA
            return []
        try:
            with open(ARCHIVO_ORDENE_DIR, mode="r", encoding="utf-8") as archivo:
                return json.load(archivo)
        except (json.JSONDecodeError, FileNotFoundError):
            return []

class print_ordeñe():
    @staticmethod
    def print_ordeñe() -> None:
        DATOS_ARCHIVO: dict = carga_jons.cargar_ordeñe()
        for vaca in DATOS_ARCHIVO.values():
            print("------------------------------------")
            print(f"ID: {vaca['id']}")
            print(f"Litros: {vaca['litros']}")
            print(f"Temperatura: {vaca['temperatura_tanque']} °C")
            print(f"Turno: {vaca['turno']}")
        print("------------------------------------")

class guardar_json_ordeñe():
    @staticmethod
    def guardar_ordeñe(ordeñe: dict, tipo_accion: str) -> None:
        with open(ARCHIVO_ORDENE_DIR, mode=tipo_accion, encoding="utf-8") as archivo:
            json.dump(ordeñe, archivo, indent=4, ensure_ascii=False)
