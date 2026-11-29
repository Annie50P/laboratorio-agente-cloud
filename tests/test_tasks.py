import unittest
from tasks import agregar_tarea, completar_tarea, pendientes


class TestTasks(unittest.TestCase):
    def test_agregar_tarea(self):
        tareas = []
        tarea = agregar_tarea(tareas, "Leer documentación", " Estudio ")
        self.assertEqual(tarea["titulo"], "Leer documentación")
        self.assertEqual(tarea["categoria"], "Estudio")
        self.assertFalse(tarea["completada"])

    def test_agregar_tarea_categoria_vacia(self):
        with self.assertRaises(ValueError):
            agregar_tarea([], "Leer documentación", "   ")

    def test_completar_tarea(self):
        tareas = []
        agregar_tarea(tareas, "Practicar", "Estudio")
        completar_tarea(tareas, 1)
        self.assertEqual(pendientes(tareas), [])

    def test_pendientes_filtra_por_categoria_sin_distinguir_mayusculas(self):
        tareas = []
        estudio = agregar_tarea(tareas, "Leer", "Estudio")
        agregar_tarea(tareas, "Cocinar", "Hogar")

        self.assertEqual(pendientes(tareas, "eSTUDIO"), [estudio])
        self.assertEqual(pendientes(tareas, " Estudio "), [estudio])
        self.assertEqual(pendientes(tareas, "Inexistente"), [])


if __name__ == "__main__":
    unittest.main()
