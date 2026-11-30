import gestion_json as do_json
import ordeñe as gestion_ordeñe

MENU_PRINCIPAL = {
    "1": ("Ver ordeñe", lambda: do_json.print_ordeñe.print_ordeñe()),
    "2": ("Simular ordeñe", lambda: gestion_ordeñe.ordeñe.simular_ordeñe()),
    "3": ("Crear ordeñe", lambda: gestion_ordeñe.crud_ordeñe.agregar_vaca()),
    "4": ("Modificar paramtros ordeñe", lambda: gestion_ordeñe.crud_ordeñe.editar_vaca()),
    "5": ("Eliminar bovino", lambda: gestion_ordeñe.crud_ordeñe.eliminar_vaca()),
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