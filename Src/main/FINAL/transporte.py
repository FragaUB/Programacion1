import json
import visualizar_datos as vd
import paquete_depachado as pd
class Transporte:
    def __init__(self, _identificacion, _capacidad_max : float):
        self.identificacion = _identificacion
        self.capacidad_max = _capacidad_max
        self.paquetes = []
        self.peso_actual = 0.0

    def agregar_paquete(self, paquetes):
        for paquete in paquetes:
            if self.peso_actual + paquete.peso <= self.capacidad_max:
                self.paquetes.append(paquete)
                self.peso_actual += paquete.peso
                Nuevo_paquete_despachado = pd.PaqueteDespachado(self, paquete, self.identificacion, self.tipo)
                pd.PaqueteDespachado.cargar_paquete_json(Nuevo_paquete_despachado)
                return True
        return False

    def calcular_capacidad_disponible(self):
        return self.capacidad_max - self.peso_actual

class TrenElectrico(Transporte):
    def __init__(self, identificacion, capacidad_max):
        super().__init__(identificacion, capacidad_max)
        self.tipo = "Electrico"
        self.costo_por_kg = 50

    def calcular_costo(self, paquete):
        return paquete.peso * self.costo_por_kg

class TrenDiesel(Transporte):
    def __init__(self, identificacion, capacidad_max):
        super().__init__(identificacion, capacidad_max)
        self.tipo = "Diesel"
        self.costo_por_kg = 100

    def calcular_costo(self, paquete):
        return paquete.peso * self.costo_por_kg

# Funcionalidaddes CRUD

def guardar_formaciones(archivo, formaciones):
    with open(archivo, "w", encoding="utf-8") as f:
        json.dump({"trenes": formaciones},f,indent=4,ensure_ascii=False)

def vef_id(formaciones, identificacion):
    for formacion in formaciones:
            if formacion["identificacion"] == identificacion:
                print("Error: ya existe una formacion con ese ID.")
                return

def crear_formacion(archivo):
    print("\n=== CREAR FORMACION ===")
    formaciones = vd.Visualizar_datos.visualizar_trenes(archivo)
    identificacion = input("Ingrese identificacion: ").strip().upper()
    vef_id(formaciones, identificacion)
    tipo = input("Tipo (Electrico/Diesel): ").strip().capitalize()
    if tipo not in ("Electrico", "Diesel"):
        print("Tipo de tren invalido.")
        return
    try:
        capacidad = float(input("Capacidad maxima en kg: "))
        if capacidad <= 0:
            print("La capacidad debe ser mayor a cero.")
            return
    except ValueError:
        print("Error: debe ingresar un valor numerico.")
        return
    nueva_formacion = Transporte(identificacion, capacidad)
    nueva_formacion.tipo = tipo
    formaciones.append(nueva_formacion)
    guardar_formaciones(archivo, formaciones)
    print("Formacion creada correctamente.")

def modificar_formacion(archivo):
    print("\n=== MODIFICAR FORMACION ===")
    formaciones = vd.Visualizar_datos.visualizar_trenes(archivo)
    if not formaciones:
        print("No hay formaciones registradas.")
        return
    identificacion = input("Ingrese el ID de la formacion: ").strip().upper()
    for formacion in formaciones:
        if formacion["identificacion"] == identificacion:
            print("\nFormacion encontrada.")
            print("Deje vacio un campo para conservar su valor.")
            nuevo_tipo = input(f"Nuevo tipo ({formacion['tipo']}): ").strip().capitalize()
            if nuevo_tipo:
                if nuevo_tipo not in ("Electrico", "Diesel"):
                    print("Tipo invalido.")
                    return
                formacion["tipo"] = nuevo_tipo
            nueva_capacidad = input(f"Nueva capacidad ({formacion['capacidad_max']}): ").strip()
            if nueva_capacidad:
                try:
                    capacidad = float(nueva_capacidad)
                    if capacidad <= 0:
                        print("La capacidad debe ser mayor a cero.")
                        return
                    formacion["capacidad_max"] = capacidad
                except ValueError:
                    print("Debe ingresar un valor numerico.")
                    return
            guardar_formaciones(archivo, formaciones)
            print("Formacion modificada correctamente.")
            return
    print("No se encontro la formacion indicada.")

def eliminar_formacion(archivo):
    print("\n=== ELIMINAR FORMACION ===")
    formaciones = vd.Visualizar_datos.visualizar_trenes(archivo)
    if not formaciones:
        print("No hay formaciones registradas.")
        return
    identificacion = input("Ingrese el ID de la formacion: ").strip().upper()
    for formacion in formaciones:
        if formacion["identificacion"] == identificacion:
            confirmacion = input(f"¿Desea eliminar {identificacion}? (S/N): ").strip().upper()
            if check_si_tiene_paquetes(archivo, formacion):
                return
            if confirmacion == "S":
                formaciones.remove(formacion)
                guardar_formaciones(archivo, formaciones)
                print("Formacion eliminada correctamente.")
            else:
                print("Operacion cancelada.")
            return
    print("No se encontro la formacion indicada.")


def check_si_tiene_paquetes(archivo, formacion):
    if "paquetes" in formacion and formacion["paquetes"]:
        print("Error: la formacion tiene paquetes asignados. No se puede eliminar.")
        return True
    return False