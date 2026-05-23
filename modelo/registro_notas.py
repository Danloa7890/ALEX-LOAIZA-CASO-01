from modelo.estudiante import Estudiante
from modelo.asignatura import Asignatura
from modelo.nota import Nota

class RegistroNotas:
    def __init__(self):
        self._estudiantes = []
        self._asignaturas = []
        self._notas = []

    @property
    def estudiantes(self):
        return self._estudiantes

    @property
    def asignaturas(self):
        return self._asignaturas

    @property
    def notas(self):
        return self._notas

    def agregar_estudiante(self, matricula, nombre):
        for est in self._estudiantes:
            if est.matricula == matricula:
                raise ValueError("El estudiante ya existe")
        estudiante = Estudiante(matricula, nombre)
        self._estudiantes.append(estudiante)

    def agregar_asignatura(self, codigo, nombre):
        for asig in self._asignaturas:
            if asig.codigo == codigo:
                raise ValueError("La asignatura ya existe")
        asignatura = Asignatura(codigo, nombre)
        self._asignaturas.append(asignatura)

    def registrar_nota(self, matricula, codigo_asignatura, calificacion):
        estudiante_encontrado = None
        for est in self._estudiantes:
            if est.matricula == matricula:
                estudiante_encontrado = est
                break
        if not estudiante_encontrado:
            raise ValueError("Estudiante no encontrado")

        asignatura_encontrada = None
        for asig in self._asignaturas:
            if asig.codigo == codigo_asignatura:
                asignatura_encontrada = asig
                break
        if not asignatura_encontrada:
            raise ValueError("Asignatura no encontrada")

        nota = Nota(estudiante_encontrado, asignatura_encontrada, calificacion)
        self._notas.append(nota)

    def promedio_estudiante(self, matricula):
        notas_est = self.obtener_notas_estudiante(matricula)
        if not notas_est:
            return 0.0
        suma = sum(n.calificacion for n in notas_est)
        return suma / len(notas_est)

    def obtener_notas_estudiante(self, matricula):
        estudiante_existe = False
        for est in self._estudiantes:
            if est.matricula == matricula:
                estudiante_existe = True
                break
        if not estudiante_existe:
            raise ValueError("Estudiante no encontrado")

        notas_est = []
        for n in self._notas:
            if n.estudiante.matricula == matricula:
                notas_est.append(n)
        return notas_est
