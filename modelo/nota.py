from modelo.estudiante import Estudiante
from modelo.asignatura import Asignatura

class Nota:
    def __init__(self, estudiante, asignatura, calificacion):
        if not isinstance(estudiante, Estudiante):
            raise TypeError("El estudiante debe ser una instancia de la clase Estudiante")
        if not isinstance(asignatura, Asignatura):
            raise TypeError("La asignatura debe ser una instancia de la clase Asignatura")
        if not isinstance(calificacion, (int, float)):
            raise TypeError("La calificacion debe ser un numero")
        if not (0 <= calificacion <= 20):
            raise ValueError("La calificacion debe estar entre 0 y 20")
        self._estudiante = estudiante
        self._asignatura = asignatura
        self._calificacion = float(calificacion)

    @property
    def estudiante(self):
        return self._estudiante

    @property
    def asignatura(self):
        return self._asignatura

    @property
    def calificacion(self):
        return self._calificacion

    @calificacion.setter
    def calificacion(self, nueva_calificacion):
        if not isinstance(nueva_calificacion, (int, float)):
            raise TypeError("La calificacion debe ser un numero")
        if not (0 <= nueva_calificacion <= 20):
            raise ValueError("La calificacion debe estar entre 0 y 20")
        self._calificacion = float(nueva_calificacion)
