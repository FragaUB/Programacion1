import main.FINAL.gestion_json as vd
import transporte as tr

MENU_PRINCIPAL = {
    "1": ("Ver trenes", lambda: vd.Visualizar_datos.visualizar_trenes()), # lISTO
    "2": ("Ver paquetes embalados", lambda: vd.Visualizar_datos.visualizar_paquetes()), # LISTO
    "3": ("Ver paquetes despachados", lambda: vd.Visualizar_datos.visualizar_paquetes_despachados()),
    "4": ("Despachar paquetes", None),
    "5": ("Crear una formacion", lambda: tr.crear_formacion()),
    "6": ("Modificar formacion", lambda: tr.modificar_formacion()),
    "7": ("Eliminar formaciones", lambda: tr.eliminar_formacion()),
}

class Menu():
    @staticmethod
    def mostrar_opciones(titulo, opciones, texto_salida):
        print(f"\n=== {titulo} ===")
        for clave, nombre in opciones.items():
            print(f"  {clave}. {nombre[0]}")
        print(f"  0. {texto_salida}")

    @staticmethod
    def cargar_menu_principal() -> None:
        while True:
            Menu.mostrar_opciones("Bienvenido a FerroCargas - Menu Principal", MENU_PRINCIPAL, "Salir del programa")
            eleccion = input("¿Qué te gustaria gestionar?: ").strip()
            try:
                if eleccion == "0":
                    print("¡Hasta luego!")
                    break
                if eleccion in MENU_PRINCIPAL:
                    print(f"Has seleccionado: {MENU_PRINCIPAL[eleccion][0]}")
                    accion_seleccionada = MENU_PRINCIPAL[eleccion][1]
                    if accion_seleccionada is not None:
                        accion_seleccionada()
                    else:
                        print("Funcionalidad pendiente de implementar.")
                else:
                    print("Opción inválida, probá de nuevo.")
            except Exception as e:
                print(f"Error al procesar la opción: {e}")