import unittest
from tasks import agregar_tarea, completar_tarea, eliminar_tarea, pendientes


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

    def test_eliminar_tarea(self):
        tareas = []
        tarea = agregar_tarea(tareas, "Practicar", "Estudio")

        self.assertIs(eliminar_tarea(tareas, 1), tarea)
        self.assertEqual(tareas, [])

    def test_eliminar_tarea_id_inexistente(self):
        with self.assertRaisesRegex(ValueError, "^Tarea no encontrada$"):
            eliminar_tarea([], 1)

    def test_eliminar_tarea_conserva_ids(self):
        tareas = []
        agregar_tarea(tareas, "Primera", "Estudio")
        agregar_tarea(tareas, "Segunda", "Estudio")
        agregar_tarea(tareas, "Tercera", "Estudio")

        eliminar_tarea(tareas, 2)

        self.assertEqual([tarea["id"] for tarea in tareas], [1, 3])

    def test_agregar_tarea_despues_de_eliminar_conserva_ids_unicos(self):
        tareas = []
        agregar_tarea(tareas, "Primera", "Estudio")
        agregar_tarea(tareas, "Segunda", "Estudio")
        agregar_tarea(tareas, "Tercera", "Estudio")
        eliminar_tarea(tareas, 1)

        nueva = agregar_tarea(tareas, "Cuarta", "Estudio")

        self.assertEqual([tarea["id"] for tarea in tareas], [2, 3, 4])
        self.assertIs(completar_tarea(tareas, 4), nueva)
        self.assertTrue(nueva["completada"])

    def test_pendientes_filtra_por_categoria_sin_distinguir_mayusculas(self):
        tareas = []
        estudio = agregar_tarea(tareas, "Leer", "Estudio")
        agregar_tarea(tareas, "Cocinar", "Hogar")

        self.assertEqual(pendientes(tareas, "eSTUDIO"), [estudio])
        self.assertEqual(pendientes(tareas, " Estudio "), [estudio])
        self.assertEqual(pendientes(tareas, "Inexistente"), [])


if __name__ == "__main__":
    unittest.main()
