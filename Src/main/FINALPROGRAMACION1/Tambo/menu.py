MENU_PRINCIPAL = {
    "1": ("Ver ordeñe", lambda: None),
    "2": ("Simular ordeñe", lambda: None),
    "3": ("Ver paquetes despachados", lambda: None),
    "5": ("Crear ordeñe", None),
    "6": ("Modificar paramtros ordeñe", None),
    "7": ("Eliminar bovino", None),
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
            Menu.mostrar_opciones("Bienvenido al sistema lactal - Menu Principal", MENU_PRINCIPAL, "Salir del programa")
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