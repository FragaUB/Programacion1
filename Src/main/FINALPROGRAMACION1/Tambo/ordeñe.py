import random
import gestion_json as do_json

class ordeñe():
    @staticmethod
    def pedir_cantidad() -> int:
        while True:
            try:
                    cant = int(input(">> Ingrese la cantidad de vacas a gestionar: "))
                    if cant > 0:
                        return cant
                    else:
                        return
            except ValueError:
                print("No se puede ingresar caracteres no numericos:")

    @staticmethod
    def simular_ordeñe() -> None:
        cantidad_vacas = ordeñe.pedir_cantidad()
        turno_nuevo = crud_ordeñe.pedir_turno()
        ordeñes = []
        for vaca_id in range(1, cantidad_vacas + 1):
            litros = round(random.uniform(8.0, 25.0), 2)
            temperatura_tanque = round(random.uniform(3.0, 7.0), 2)
            registro_ordeñe = {
                "id": f"VACA_{vaca_id:03d}",
                "litros": litros,
                "temperatura_tanque": temperatura_tanque,
                "turno": turno_nuevo
            }
            ordeñes.append(registro_ordeñe)
        do_json.guardar_json_ordeñe.guardar_ordeñe(ordeñes, "w")
        print("Ckeckpoint post crear lista")

class crud_ordeñe():
    @staticmethod
    def eliminar_vaca() -> None:
        ordeñe = do_json.carga_jons.cargar_ordeñe()
        id_vaca = crud_ordeñe.pedir_id()
        if not crud_ordeñe.vef_id(ordeñe, id_vaca):
            print("No se encontró una vaca con ese ID.")
            return

        for vaca in ordeñe:
            if vaca["id"] == id_vaca:
                ordeñe.remove(vaca)
                print(f"\nLa vaca {id_vaca} fue eliminada correctamente.")
                break
        do_json.guardar_json_ordeñe.guardar_ordeñe(ordeñe, "w")

    @staticmethod
    def editar_vaca() -> None:
        id_vaca = crud_ordeñe.pedir_id()
        ordeñe = do_json.carga_jons.cargar_ordeñe()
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
        do_json.guardar_json_ordeñe.guardar_ordeñe(ordeñe, "w")

    @staticmethod
    def agregar_vaca() -> None:
        id_vaca = crud_ordeñe.pedir_id()
        ordeñe = do_json.carga_jons.cargar_ordeñe()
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
        do_json.guardar_json_ordeñe.guardar_ordeñe(ordeñe, "a")
        print("\n¡Ordeñe agregado correctamente!")

    @staticmethod
    def pedir_id() -> str:
        while True:
            try:
                id_vaca = input("Ingrese el ID de la vaca (ej: VACA_011): ").strip().upper()
                if id_vaca:
                    return id_vaca
                print("El ID no puede estar vacío.")
            except ValueError:
                print("Error; Ingrese un valor valido")

    @staticmethod
    def vef_id(ordeñe: list, id_vaca: str) -> bool:
        for vaca in ordeñe:
            if vaca["id"] == id_vaca:
                return True
        return False

    @staticmethod
    def pedir_litros() -> float:
        while True:
            try:
                litros = float(input(">> Ingrese el número de litros: "))
                if litros > 0:
                    return litros
                print("Los litros deben ser mayores a cero.")
            except ValueError:
                print("Error: debe ingresar un valor numérico.")

    @staticmethod
    def pedir_temperatura() -> float:
        while True:
            try:
                temperatura = float(input(">> Ingrese la temperatura del tanque: "))
                if temperatura > 0:
                    return temperatura
                print("La temperatura debe ser mayor a cero.")
            except ValueError:
                print("Error: debe ingresar un valor numérico.")
    
    @staticmethod
    def pedir_turno() -> str:
        while True:
            try:
                turno_opciones = ("Mañana", "Tarde")
                turno = int(input(">> Ingrese el turno (1. Mañana/ 2. Tarde): "))
                if turno == 1:
                    return turno_opciones[0]
                elif turno == 2:
                    return turno_opciones[1]
                else:
                    print("Opcion no valida!")
                    print("Error: debe ingresar Mañana o Tarde.")
                    return
            except ValueError:
                print("No se puede valores por fuera de lo numerico")