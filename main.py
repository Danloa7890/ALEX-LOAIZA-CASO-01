from modelo.registro_notas import RegistroNotas

registro = RegistroNotas()

registro.agregar_estudiante("20260001", "Danilo Loaiza")
registro.agregar_estudiante("20260002", "Alex Gomezcuello")

registro.agregar_asignatura("POO", "Programacion Orientada a Objetos")
registro.agregar_asignatura("BD", "Bases de Datos")

registro.registrar_nota("20260001", "POO", 18.5)
registro.registrar_nota("20260001", "BD", 15.0)
registro.registrar_nota("20260002", "POO", 12.0)

promedio_ana = registro.promedio_estudiante("20260001")
print(f"Estudiante: Danilo Loaiza")
print(f"Notas registradas:")
for nota in registro.obtener_notas_estudiante("20260001"):
    print(f" - {nota.asignatura.nombre}: {nota.calificacion}")
print(f"Promedio: {promedio_ana}")
