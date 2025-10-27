tareas = []

nextId = 1

def menu_principal():
    print("\n" + "="*50)
    print("TASKLIST:")
    print("="*50)
    print("1. Agregar Tarea")
    print("2. Listar Tarea")
    print("3. Marcar tarea realizada")
    print("4. Eliminar tarea")
    print("5. Filtrar tareas por etiqueta")
    print("6. Agregar etiqueta a tarea existente")
    print("7. Ver todas las etiquetas")
    print("8. Salir")
    print("="*50)

def agregar_tarea():
    global nextId
    
    titulo = input("Titulo: ").strip()
    if not titulo:
        print("Título vacio, omitiendo tarea...")
        return
    
    etiquetas_input = input("Etiquetas (separadas por comas, ej: trabajo,urgente): ").strip()
    etiquetas = []
    if etiquetas_input:
        etiquetas = [e.strip().lower() for e in etiquetas_input.split(",") if e.strip()]
    
    tareas.append([nextId, titulo, False, etiquetas])
    nextId+=1
    if etiquetas:
        print(f"Tarea agregada con etiquetas: {', '.join(etiquetas)}")
    else:
        print("Tarea agregada sin etiquetas")
    
def listar_tarea():
    if not tareas:
        print("NO hay tareas")    
        return
    print("\n" + "="*80)
    print(f"{'ID':<4} | {'Estado':<7} | {'Titulo':<30} | {'Etiquetas'}")
    print("="*80)
    
    for t in tareas:
        estado = "OK" if t[2] else "NOT"
        etiquetas_str = ", ".join(t[3]) if t[3] else "sin etiquetas"
        print(f"{t[0]:<4} | {estado:<7} | {t[1]:<30} | {etiquetas_str}")
    print("="*80)

def marcar_tarea():
    if not tareas:
        print("NO hay tareas")    
        return
    
    try:
        tid = int(input("Id de la tarea a marcar como realizada: ").strip())
    except ValueError:
        print("Id inválido")
        return
    
    for t in tareas:
        if t[0] == tid:
            t[2] = True
            print("Tarea realizada")
            return
    print("No existe el Id")

def eliminar_tarea():
    if not tareas:
        print("NO hay tareas")    
        return
    
    try:
        tid = int(input("Id de la tarea que desea eliminar: ").strip())
    except ValueError:
        print("Id inválido")
        return
    
    for i, t in enumerate(tareas):
        if t[0] == tid:
            del tareas[i]
            print("Tarea eliminada")
            return
    print("No existe ese Id")

def filtrar_por_etiqueta():
    if not tareas:
        print("NO hay tareas")
        return
    
    etiqueta = input("Ingrese la etiqueta a filtrar: ").strip().lower()
    if not etiqueta:
        print("Etiqueta vacia")
        return
    
    tareas_filtradas = [t for t in tareas if etiqueta in t[3]]
    
    if not tareas_filtradas:
        print(f"No hay tareas con la etiqueta '{etiqueta}'")
        return
    
    print(f"\nTareas con etiqueta '{etiqueta}':")
    print("="*80)
    print(f"{'ID':<4} | {'Estado':<7} | {'Titulo':<30} | {'Etiquetas'}")
    print("="*80)
    
    for t in tareas_filtradas:
        estado = "OK" if t[2] else "NOT"
        etiquetas_str = ", ".join(t[3])
        print(f"{t[0]:<4} | {estado:<7} | {t[1]:<30} | {etiquetas_str}")
    print("="*80)

def agregar_etiqueta_existente():
    if not tareas:
        print("NO hay tareas")
        return
    
    try:
        tid = int(input("Id de la tarea para agregar etiquetas: ").strip())
    except ValueError:
        print("Id inválido")
        return
    
    for t in tareas:
        if t[0] == tid:
            print(f"Etiquetas actuales: {', '.join(t[3]) if t[3] else 'sin etiquetas'}")
            nuevas_etiquetas = input("Nuevas etiquetas (separadas por comas): ").strip()
            if nuevas_etiquetas:
                etiquetas_lista = [e.strip().lower() for e in nuevas_etiquetas.split(",") if e.strip()]
                for etiq in etiquetas_lista:
                    if etiq not in t[3]:
                        t[3].append(etiq)
                print(f"Etiquetas actualizadas: {', '.join(t[3])}")
            else:
                print("No se agregaron etiquetas")
            return
    print("No existe ese Id")

def ver_todas_etiquetas():
    if not tareas:
        print("NO hay tareas")
        return
    
    todas_etiquetas = set()
    for t in tareas:
        todas_etiquetas.update(t[3])
    
    if not todas_etiquetas:
        print("No hay etiquetas en ninguna tarea")
        return
    
    print("\nEtiquetas disponibles:")
    print("-" * 30)
    for etiq in sorted(todas_etiquetas):
        count = sum(1 for t in tareas if etiq in t[3])
        print(f"  - {etiq} ({count} tarea(s))")
    print("-" * 30)
    
while (True):
    menu_principal()
    
    op = input("Digite la opción: ").strip()
    if op=="1":
        agregar_tarea()
    elif op=="2":
        listar_tarea()
    elif op=="3":
        marcar_tarea()
    elif op=="4":
        eliminar_tarea()
    elif op=="5":
        filtrar_por_etiqueta()
    elif op=="6":
        agregar_etiqueta_existente()
    elif op=="7":
        ver_todas_etiquetas()
    elif op=="8":
        print("Hasta la próxima...")
        break
    else:
        print("Opción inválida")