class Estudiante:
    def __init__(self, matricula, nombre):
        if not matricula or not isinstance(matricula, str) or not matricula.strip():
            raise ValueError("La matricula no puede estar vacia")
        if not nombre or not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre no puede estar vacio")
        self._matricula = matricula.strip()
        self._nombre = nombre.strip()

    @property
    def matricula(self):
        return self._matricula

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        if not nuevo_nombre or not isinstance(nuevo_nombre, str) or not nuevo_nombre.strip():
            raise ValueError("El nombre no puede estar vacio")
        self._nombre = nuevo_nombre.strip()
