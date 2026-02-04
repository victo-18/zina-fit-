from Manejo_flask.cliente import Cliente
from Manejo_flask.conexion import ConectarDB


# Definicioon de la clase cliente DAO
class ClienteDao:
    SELECCIONAR = "SELECT * FROM cliente ORDER BY id"
    SELECCIONAR_ID = 'SELECT * FROM cliente WHERE id=%s'
    INSERTAR = 'INSERT INTO cliente(nombre,apellido,edad,membresia) VALUES(%s,%s,%s,%s)'
    ACTUALIZAR = 'UPDATE cliente SET nombre=%s,apellido=%s,edad=%s,membresia=%s WHERE id=%s'
    ELIMINAR = 'DELETE FROM cliente WHERE id=%s'

    # Metodos de la clase
    @classmethod
    def seleccionar(cls):
        '''
        Ejecuta la consulta para obtener todos los clientes de la base de datos.

        Establece una conexión y utiliza un cursor para ejecutar la sentencia SELECT.
        Itera sobre los resultados obtenidos para reconstruir y retornar una lista
        de objetos de tipo Cliente.

        Returns:
        list: Una lista de objetos Cliente.
        '''
        conexion = None
        try:
            conexion = ConectarDB.obtenerConexion()  # Crear la conexion
            cursor = conexion.cursor()  # Creamos el cursor
            cursor.execute(cls.SELECCIONAR)  # Ejecutamos la consulta
            registros = cursor.fetchall()  # Obtenemos los datos
            clientes = []
            for registros in registros:  # Iteramos los datos
                # Reconstruimos el objecto clienta
                cliente = Cliente(registros[0], registros[1], registros[2], registros[3], registros[4])
                clientes.append(cliente)  # Agregamos los datos a la lista
            return clientes
        except Exception as e:
            print(f"Error al seleccionar cliente: {e}")
        finally:
            if conexion is not None:
                cursor.close()  # Cerramos la conexion
                ConectarDB.liberarConexion(conexion)  # Liberamos la conexion

    @classmethod
    def selecionar_id(cls,id):
        ''''
        Metodo que ejecuta la sentencia para seleccionar un cliente por id
        El metodo recibe el id del cliente a buscar en la base de datos
        Crea un objeto de conexion y un cursor para ejecutar la sentencia
        Args:
            id cliente
        Returns:
            un objecto con  el cliente selecionado
         Finalmente se libera la conexion del pool de conecxiones
        '''
        try:
            conexion = ConectarDB.obtenerConexion()
            cursor = conexion.cursor()
            valores =(id,)
            cursor.execute(cls.SELECCIONAR_ID,valores)
            registro = cursor.fetchone()
            print(registro)
            cliente = Cliente(registro[0], registro[1], registro[2], registro[3], registro[4])
            return cliente

        except Exception as e:
            print(f"Error al seleccionar cliente por id: {e}")
        finally:
            if conexion is not None:
                cursor.close()
                ConectarDB.liberarConexion(conexion)

    # Metodo para insertar un nuevo usuario
    @classmethod
    def isertarUsuario(cls, cliente):
        '''
        Metodo para ejecutar la sentecia INSERT INTO de mysql

        Extablece una conexion con la base de datos atravez de un pool de conexiones.
        Recibe un objeto de tipo cliente, crea una conexion, utiliza un objeto cursor para ejecutar
        ejecutar la sentencia INSERT INTO cliente.
        Args:
            cliente (objeto): Una objeto de tipo Cliente.
        Returns:
            mensaje (str): Mensaje de ejecutar la sentencia.
        '''
        try:
            conexion = ConectarDB.obtenerConexion()
            cursor = conexion.cursor()
            valores = (cliente.nombre, cliente.apellido, cliente.edad, cliente.membresia)
            cursor.execute(cls.INSERTAR, valores)
            conexion.commit()
            return f"Cliente {cliente.nombre} adicionado con exito"
        except Exception as e:
            print(f"Error al insertar el usuario: {e}")
        finally:
            if conexion is not None:
                cursor.close()
                ConectarDB.liberarConexion(conexion)

    # Metodo para actualizar un cliente en la DB
    @classmethod
    def actualizarCliente(cls, cliente):
        '''
        Metodo para actualizar un cliente utlilizando la sentencia UPDATE.

        La funcion crea una conexion a la BD mediante un pool de conexiones.
        Crea un objeto cursor para ejecutar la dentencia UPDATE
        Parametros:
              recibe un objeto de tipo Cliente con sua id para actualizar.
        Returns:
            mensaje (str): Mensaje de ejecutar la sentencia.
        Finaliza cerando la conexion y liberando el objeto conexion
        '''
        try:
            conexion = ConectarDB.obtenerConexion()
            cursor = conexion.cursor()
            valores = (cliente.nombre, cliente.apellido, cliente.edad, cliente.membresia, cliente.id)
            cursor.execute(cls.ACTUALIZAR, valores)
            conexion.commit()
            cliente = cursor.fetchone()
            return cliente
        except Exception as e:
            print(f"Error al actualizar cliente: {e}")
        finally:
            if conexion is not None:
                cursor.close()
                ConectarDB.liberarConexion(conexion)

    # Metodo para eliminar un usuario de la base de datos
    @classmethod
    def eliminarCliente(cls, id):
        """
         Elimina un registro de cliente de la base de datos según su ID.

         Establece una conexión con la base de datos, ejecuta la sentencia SQL
         de eliminación y confirma la transacción mediante un commit. Finalmente,
         libera los recursos de la conexión.

         Args:
            id (int/str): El identificador único del cliente que se desea eliminar.

        Returns:
            str: Un mensaje de éxito si la operación se realiza correctamente.
            None: Si ocurre un error durante el proceso (el error se imprime en consola).
        """
        try:
            conexion = ConectarDB.obtenerConexion()
            cursor = conexion.cursor()
            idEliminar = (id,)
            cursor.execute(cls.ELIMINAR, idEliminar)
            conexion.commit()
            return f"Cliente {id} eliminado con exito"
        except Exception as e:
            print(f"Error al eliminar cliente: {e}")
        finally:
            if conexion is not None:
                cursor.close()
                ConectarDB.liberarConexion(conexion)


# Bloque de prueba
if __name__ == "__main__":
    cliente_dao = ClienteDao()
    # clientes = cliente_dao.seleccionar()
    # for cliente in clientes:
    #     print(cliente)
    # cliente1 = Cliente('Gregory', 'Rodrez Pazo', 68, 600)
    # resultado = cliente_dao.isertarUsuario(cliente1)
    # print(resultado)
    # actualizar = Cliente('Gregorio', 'Rendon Ortiz', 68, 600, 6)
    # actualizado = cliente_dao.actualizarCliente(actualizar)
    # print(actualizado)
    # id = 1
    # eliminado = cliente_dao.eliminarCliente(id)
    # print(eliminado)
    selecionado=cliente_dao.selecionar_id(2)
    print(selecionado)
