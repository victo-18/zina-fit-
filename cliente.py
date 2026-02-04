# Defincion de la clase Cliente_fit-db
class Cliente:
    def __init__(self,id=None,nombre=None, apellido=None, edad=None, membresia=None):
        self._id = id
        self._nombre = nombre
        self._apellido = apellido
        self._edad = edad
        self._membresia = membresia

        # Sobre escritura del metodo str

    @property
    def id(self):
        return self._id
    @property
    def nombre(self):
        return self._nombre
    @property
    def apellido(self):
        return self._apellido
    @property
    def edad(self):
        return self._edad
    @property
    def membresia(self):
        return self._membresia
    @id.setter
    def id(self, id):
        self._id = id
    @nombre.setter
    def nombre(self, nombre):
        self._nombre = nombre
    @apellido.setter
    def apellido(self, apellido):
        self._apellido = apellido
    @edad.setter
    def edad(self, edad):
        self._edad = edad
    @membresia.setter
    def membresia(self, membresia):
        self._membresia = membresia

    def __str__(self):
        return f"id: {self.id}, Nombre: {self.nombre}, Apellido: {self.apellido}, Edad: {self.edad}, Membresia: {self.membresia}"

    # Bloque de prueba


if __name__ == "__main__":
    cliente = Cliente(123, "Prueba1", "Primer Apellido", "69")
    print(cliente)
