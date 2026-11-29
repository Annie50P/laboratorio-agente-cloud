from tasks import agregar_tarea, completar_tarea, eliminar_tarea, pendientes

tareas = []
agregar_tarea(tareas, "Estudiar agentes cloud", "Estudio")
agregar_tarea(tareas, "Preparar laboratorio", "Laboratorio")
agregar_tarea(tareas, "Tarea temporal", "Temporal")
completar_tarea(tareas, 1)
tarea_eliminada = eliminar_tarea(tareas, 3)
print(f'Tarea eliminada: {tarea_eliminada["titulo"]}')

for tarea in pendientes(tareas, "laboratorio"):
    print(f'- {tarea["id"]}: {tarea["titulo"]}')
