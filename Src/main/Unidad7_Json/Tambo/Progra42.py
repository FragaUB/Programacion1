'''
PROG_42: Implementar la gestión interactiva para ordene.json: 
1.  Crear (Agregar Vaca/Ordeñe): Pedir un ID único (ej: VACA_011). 
Validar que no exista. Solicitar litros (float), temperatura del 
tanque (float) y turno ("Mañana" o "Tarde") con bloques try-
except.
2.  Leer: Mostrar la lista de ordeñe. 
3.  Editar (Actualizar Temperatura del Tanque): Solicitar el ID de la 
vaca, validar su existencia, pedir la nueva temperatura registrada 
y actualizar. 
4.  Eliminar: Eliminar la vaca seleccionada tras validar que existe. '''

import json
import os
import random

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

def cargar_ordeñe() -> list:
    if not os.path.exists("ordene.json"):  #Aconsejado por la IA
        return []
    try:
        with open("ordene.json", mode="r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except (json.JSONDecodeError, FileNotFoundError):
        return []

def guardar_ordeñe(ordeñe: list) -> None:
    with open("ordene.json", mode="w", encoding="utf-8") as archivo:
        json.dump(ordeñe, archivo, indent=4, ensure_ascii=False)

def agregar_vaca(ordeñe: list) -> None:
    id_vaca = pedir_id()
    if vef_id(ordeñe, id_vaca):
        print("No se puede agregar la vaca. El ID ya existe.")
        return
    litros_nuevos = pedir_litros()
    temperatura_nueva = pedir_temperatura()
    turno_nuevo = pedir_turno()
    ordene_nuevo = {
        "id": id_vaca,
        "litros": litros_nuevos,
        "temperatura_tanque": temperatura_nueva,
        "turno": turno_nuevo
    }
    ordeñe.append(ordene_nuevo)
    guardar_ordeñe(ordeñe)
    print("\n¡Ordeñe agregado correctamente!")

def mostrar_ordeñe(ordeñe: list) -> None:
    if not ordeñe:
        print("\nNo hay registros de ordeñe.")
        return
    print("\n========== LISTA DE ORDEÑE ==========")
    for vaca in ordeñe:
        print("------------------------------------")
        print(f"ID: {vaca['id']}")
        print(f"Litros: {vaca['litros']}")
        print(f"Temperatura: {vaca['temperatura_tanque']} °C")
        print(f"Turno: {vaca['turno']}")
    print("====================================")

def editar_vaca(ordeñe: list) -> None:
    id_vaca = pedir_id()
    if not vef_id(ordeñe, id_vaca):
        print("No se encontró una vaca con ese ID.")
        return
    nueva_temperatura = pedir_temperatura()

    for vaca in ordeñe:
        if vaca["id"] == id_vaca:
            temperatura_anterior = vaca["temperatura_tanque"]
            vaca["temperatura_tanque"] = nueva_temperatura
            print("\nTemperatura actualizada correctamente.")
            print(f"Temperatura anterior: {temperatura_anterior} °C")
            print(f"Nueva temperatura: {nueva_temperatura} °C")
            break
    guardar_ordeñe(ordeñe)

def eliminar_vaca(ordeñe: list) -> None:
    id_vaca = pedir_id()
    if not vef_id(ordeñe, id_vaca):
        print("No se encontró una vaca con ese ID.")
        return

    for vaca in ordeñe:
        if vaca["id"] == id_vaca:
            ordeñe.remove(vaca)
            print(f"\nLa vaca {id_vaca} fue eliminada correctamente.")
            break
    guardar_ordeñe(ordeñe)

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

def main() -> None:
    ordeñe = cargar_ordeñe()
    while True:
        print("\n========== TAMBO AUTOMATIZADO ==========")
        print("1. Agregar vaca / Ordeñe")
        print("2. Mostrar lista de ordeñe")
        print("3. Editar temperatura del tanque")
        print("4. Eliminar vaca")
        print("5. Simular ordeñe")
        print("0. Salir")
        print("=======================================")
        try:
            opcion = int(input(">> Seleccione una opción: "))
            if opcion == 1:
                agregar_vaca(ordeñe)
            elif opcion == 2:
                mostrar_ordeñe(ordeñe)
            elif opcion == 3:
                editar_vaca(ordeñe)
            elif opcion == 4:
                eliminar_vaca(ordeñe)
            elif opcion == 5:
                cantidad = 10
                turno = random.choice(["Mañana", "Tarde"])
                nuevos_ordeñes = simular_ordeñe(cantidad, turno)
                ordeñe.extend(nuevos_ordeñes)
                guardar_ordeñe(ordeñe)
                print(f"\nSe generaron {cantidad} registros.")
                print(f"Turno: {turno}")
            elif opcion == 0:
                print("Finalizando programa...")
                break
            else:
                print("Opción incorrecta. Intente nuevamente.")
        except ValueError:
            print("Error: debe ingresar una opción numérica.")

if __name__ == "__main__":
    main()

'''

PROG_42: Implementar la gestión interactiva para ordene.json: 
1.  Crear (Agregar Vaca/Ordeñe): Pedir un ID único (ej: VACA_011). 
Validar que no exista. Solicitar litros (float), temperatura del 
tanque (float) y turno ("Mañana" o "Tarde") con bloques try-
except.
2.  Leer: Mostrar la lista de ordeñe. 
3.  Editar (Actualizar Temperatura del Tanque): Solicitar el ID de la 
vaca, validar su existencia, pedir la nueva temperatura registrada 
y actualizar. 
4.  Eliminar: Eliminar la vaca seleccionada tras validar que existe.

import json
import os
import random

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

def guardar_ordeñe(ordeñe: list) -> None:
    with open("ordene.json", mode="w", encoding="utf-8") as archivo:
        json.dump(ordeñe, archivo, indent=4, ensure_ascii=False)

def agregar_vaca(ordeñe: list) -> None:
    id_vaca = pedir_id()
    if vef_id(ordeñe, id_vaca):
        print("No se puede agregar la vaca. El ID ya existe.")
        return
    litros_nuevos = pedir_litros()
    temperatura_nueva = pedir_temperatura()
    turno_nuevo = pedir_turno()
    ordene_nuevo = {
        "id": id_vaca,
        "litros": litros_nuevos,
        "temperatura_tanque": temperatura_nueva,
        "turno": turno_nuevo
    }
    ordeñe.append(ordene_nuevo)
    guardar_ordeñe(ordeñe)
    print("\n¡Ordeñe agregado correctamente!")

def mostrar_ordeñe(ordeñe: list) -> None:
    if not ordeñe:
        print("\nNo hay registros de ordeñe.")
        return
    print("\n========== LISTA DE ORDEÑE ==========")
    for vaca in ordeñe:
        print("------------------------------------")
        print(f"ID: {vaca['id']}")
        print(f"Litros: {vaca['litros']}")
        print(f"Temperatura: {vaca['temperatura_tanque']} °C")
        print(f"Turno: {vaca['turno']}")
    print("====================================")

def editar_vaca(ordeñe: list) -> None:
    id_vaca = pedir_id()
    if not vef_id(ordeñe, id_vaca):
        print("No se encontró una vaca con ese ID.")
        return
    nueva_temperatura = pedir_temperatura()

    for vaca in ordeñe:
        if vaca["id"] == id_vaca:
            temperatura_anterior = vaca["temperatura_tanque"]
            vaca["temperatura_tanque"] = nueva_temperatura
            print("\nTemperatura actualizada correctamente.")
            print(f"Temperatura anterior: {temperatura_anterior} °C")
            print(f"Nueva temperatura: {nueva_temperatura} °C")
            break
    guardar_ordeñe(ordeñe)

def eliminar_vaca(ordeñe: list) -> None:
    id_vaca = pedir_id()
    if not vef_id(ordeñe, id_vaca):
        print("No se encontró una vaca con ese ID.")
        return

    for vaca in ordeñe:
        if vaca["id"] == id_vaca:
            ordeñe.remove(vaca)
            print(f"\nLa vaca {id_vaca} fue eliminada correctamente.")
            break
    guardar_ordeñe(ordeñe)



def main() -> None:
    ordeñe = cargar_ordeñe()
    while True:
        print("\n========== TAMBO AUTOMATIZADO ==========")
        print("1. Agregar vaca / Ordeñe")
        print("2. Mostrar lista de ordeñe")
        print("3. Editar temperatura del tanque")
        print("4. Eliminar vaca")
        print("5. Simular ordeñe")
        print("0. Salir")
        print("=======================================")
        try:
            opcion = int(input(">> Seleccione una opción: "))
            if opcion == 1:
                agregar_vaca(ordeñe)
            elif opcion == 2:
                mostrar_ordeñe(ordeñe)
            elif opcion == 3:
                editar_vaca(ordeñe)
            elif opcion == 4:
                eliminar_vaca(ordeñe)
            elif opcion == 5:
                cantidad = 10
                turno = random.choice(["Mañana", "Tarde"])
                nuevos_ordeñes = simular_ordeñe(cantidad, turno)
                ordeñe.extend(nuevos_ordeñes)
                guardar_ordeñe(ordeñe)
                print(f"\nSe generaron {cantidad} registros.")
                print(f"Turno: {turno}")
            elif opcion == 0:
                print("Finalizando programa...")
                break
            else:
                print("Opción incorrecta. Intente nuevamente.")
        except ValueError:
            print("Error: debe ingresar una opción numérica.")

if __name__ == "__main__":
    main()
'''