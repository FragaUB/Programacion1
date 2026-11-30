import random
import gestion_json as do_json

class ordeñe():
    @staticmethod
    def simular_ordeñe(cantidad_vacas: int, turno: str) -> list:
        ordeñes = []
        for vaca_id in range(1, cantidad_vacas + 1):
            litros = round(random.uniform(8.0, 25.0), 2)
            temperatura_tanque = round(random.uniform(3.0, 7.0), 2)
            ordeñe = {
                "id": f"VACA_{vaca_id:03d}",
                "litros": litros,
                "temperatura_tanque": temperatura_tanque,
                "turno": turno
            }
            ordeñes.append(ordeñe)
        return ordeñes

class crud_ordeñe():
    @staticmethod
    def eliminar_vaca(ordeñe: list) -> None:
        id_vaca = crud_ordeñe.pedir_id()
        if not crud_ordeñe.vef_id(ordeñe, id_vaca):
            print("No se encontró una vaca con ese ID.")
            return

        for vaca in ordeñe:
            if vaca["id"] == id_vaca:
                ordeñe.remove(vaca)
                print(f"\nLa vaca {id_vaca} fue eliminada correctamente.")
                break
        do_json.guardar_json_ordeñe(ordeñe)

    def editar_vaca(ordeñe: list) -> None:
        id_vaca = crud_ordeñe.pedir_id()
        if not crud_ordeñe.vef_id(ordeñe, id_vaca):
            print("No se encontró una vaca con ese ID.")
            return
        nueva_temperatura = crud_ordeñe.pedir_temperatura()

        for vaca in ordeñe:
            if vaca["id"] == id_vaca:
                temperatura_anterior = vaca["temperatura_tanque"]
                vaca["temperatura_tanque"] = nueva_temperatura
                print("\nTemperatura actualizada correctamente.")
                print(f"Temperatura anterior: {temperatura_anterior} °C")
                print(f"Nueva temperatura: {nueva_temperatura} °C")
                break
        do_json.guardar_json_ordeñe(ordeñe)

    def agregar_vaca(ordeñe: list) -> None:
        id_vaca = crud_ordeñe.pedir_id()
        if crud_ordeñe.vef_id(ordeñe, id_vaca):
            print("No se puede agregar la vaca. El ID ya existe.")
            return
        litros_nuevos = crud_ordeñe.pedir_litros()
        temperatura_nueva = crud_ordeñe.pedir_temperatura()
        turno_nuevo = crud_ordeñe.pedir_turno()
        ordene_nuevo = {
            "id": id_vaca,
            "litros": litros_nuevos,
            "temperatura_tanque": temperatura_nueva,
            "turno": turno_nuevo
        }
        ordeñe.append(ordene_nuevo)
        do_json.guardar_ordeñe(ordeñe)
        print("\n¡Ordeñe agregado correctamente!")

    def pedir_id() -> str:
        while True:
            try:
                id_vaca = input("Ingrese el ID de la vaca (ej: VACA_011): ").strip().upper()
                if id_vaca:
                    return id_vaca
                print("El ID no puede estar vacío.")
            except ValueError:
                print("Error; Ingrese un valor valido")

    def vef_id(ordeñe: list, id_vaca: str) -> bool:
        for vaca in ordeñe:
            if vaca["id"] == id_vaca:
                return True
        return False


    def pedir_litros() -> float:
        while True:
            try:
                litros = float(input(">> Ingrese el número de litros: "))
                if litros > 0:
                    return litros
                print("Los litros deben ser mayores a cero.")
            except ValueError:
                print("Error: debe ingresar un valor numérico.")

    def pedir_temperatura() -> float:
        while True:
            try:
                temperatura = float(input(">> Ingrese la temperatura del tanque: "))
                if temperatura > 0:
                    return temperatura
                print("La temperatura debe ser mayor a cero.")
            except ValueError:
                print("Error: debe ingresar un valor numérico.")

    def pedir_turno() -> str:
        while True:
            turno_opciones = ("Mañana", "Tarde")
            turno = input(">> Ingrese el turno (Mañana/Tarde): ").strip().lower()
            if turno in turno_opciones:
                return turno
            print("Error: debe ingresar Mañana o Tarde.")