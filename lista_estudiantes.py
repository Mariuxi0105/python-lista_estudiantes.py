class Estudiante:
    """Clase que representa a un estudiante en el sistema académico."""

    def __init__(self, nombre: str, matricula: str, materia: str):
        # Tres atributos requeridos por la tarea
        self.nombre = nombre
        self.matricula = matricula
        self.materia = materia
        self.notas = []  # Lista interna para guardar las calificaciones

    # Método 1: Agregar una nota al estudiante
    def registrar_nota(self, calificacion: float) -> None:
        if 0 <= calificacion <= 10:
            self.notas.append(calificacion)
            print(f"[+] Nota {calificacion:.2f} registrada correctamente para {self.nombre}.")
        else:
            print(f"[-] Error: La nota {calificacion} no es válida (debe ser entre 0 y 10).")

    # Método 2: Calcular el promedio y mostrar el reporte del estudiante
    def mostrar_reporte(self) -> None:
        # Lógica para calcular el promedio de la lista de notas
        promedio = sum(self.notas) / len(self.notas) if self.notas else 0.0
        estado = "Aprobado" if promedio >= 7.0 else "Reprobado"

        print(f"\n--------------------------------------------------")
        print(f"FICHA ACADÉMICA DEL ESTUDIANTE")
        print(f"--------------------------------------------------")
        print(f"Estudiante: {self.nombre}")
        print(f"Matrícula:  {self.matricula}")
        print(f"Materia:    {self.materia}")
        print(f"Notas:      {self.notas}")
        print(f"Promedio:   {promedio:.2f} ({estado})")
        print(f"--------------------------------------------------")


# --- Creación del Listado de Estudiantes ---
if __name__ == "__main__":
    print("==================================================")
    print("      SISTEMA DE GESTIÓN DE ESTUDIANTES           ")
    print("==================================================\n")

    # Crear un listado (una lista de Python que guarda los objetos Estudiante)
    lista_alumnos = []

    # Objeto 1: Estudiante Mariuxi
    estudiante1 = Estudiante("Mariuxi", "MAT-2026-001", "Programación")
    estudiante1.registrar_nota(10.0)
    estudiante1.registrar_nota(10.0)
    lista_alumnos.append(estudiante1) # Lo agregamos al listado

    # Objeto 2: Estudiante Carlos
    estudiante2 = Estudiante("Carlos Pérez", "MAT-2026-002", "Programación")
    estudiante2.registrar_nota(6.0)
    estudiante2.registrar_nota(5.5)
    lista_alumnos.append(estudiante2) # Lo agregamos al listado

    # Objeto 3: Estudiante Ana
    estudiante3 = Estudiante("Ana López", "MAT-2026-003", "Programación")
    estudiante3.registrar_nota(10.0)
    estudiante3.registrar_nota(9.5)
    lista_alumnos.append(estudiante3) # Lo agregamos al listado

    # Recorrer el listado de estudiantes y mostrar el reporte de cada uno
    print("\nGenerando reportes automáticos del listado...")
    for alumno in lista_alumnos:
        alumno.mostrar_reporte()
