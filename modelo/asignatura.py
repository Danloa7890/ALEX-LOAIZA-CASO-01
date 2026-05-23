class Asignatura:
    def __init__(self, codigo, nombre):
        if not codigo or not isinstance(codigo, str) or not codigo.strip():
            raise ValueError("El codigo no puede estar vacio")
        if not nombre or not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre no puede estar vacio")
        self._codigo = codigo.strip()
        self._nombre = nombre.strip()

    @property
    def codigo(self):
        return self._codigo

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        if not nuevo_nombre or not isinstance(nuevo_nombre, str) or not nuevo_nombre.strip():
            raise ValueError("El nombre no puede estar vacio")
        self._nombre = nuevo_nombre.strip()
