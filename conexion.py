from mysql.connector import Error
from mysql.connector import pooling


# Definicion de la clase para la creacion de un pool de conexiones
class ConectarDB:
    # Credenciales de acceso a la base de  datos
    DATABASE = 'zona_fit_db'
    HOST = 'localhost'
    USER = 'root'
    PASSWORD = 'NuevaContraseña123'
    PORT = '3306'
    POOL_NAME = 'zona_fit_db'
    POOL_ZISE = 5
    pool = None

    # Metodo para la creacion de un pool de conexiones
    @classmethod
    def obtener_pool(cls):
        '''
        El metodo obtener conexion es un metodo de clase que crea un pool de conexiones
        Verifica si el pool esta vacio para poder creal el pooling.
        Se le pasan las credenciales de la base de datos para realizar la conexion.
        Return
            retorna un pool de conexion

        '''
        if cls.pool is None:
            try:
                # Creacion del pool de conecciones
                cls.pool = pooling.MySQLConnectionPool(
                    host=cls.HOST,
                    user=cls.USER,
                    password=cls.PASSWORD,
                    port=cls.PORT,
                    database=cls.DATABASE,
                    pool_name=cls.POOL_NAME,
                    pool_size=cls.POOL_ZISE,
                )
                return cls.pool
            except Error as e:
                print(f"Error al crear el pool de conexion: {e}")
        else:
            return cls.pool

        # Definir metodos de clase
        # Obtener conexioon permite al usuario hacer uso de un objecto del pool de conexiones

    @classmethod
    def obtenerConexion(cls):
        return cls.obtener_pool().get_connection()

    # Metodo para liberar la conexion, debuelve el objecto al ser liberado
    @classmethod
    def liberarConexion(cls, conexion):
        conexion.close()


# Bloque de prueba
if __name__ == '__main__':
    pool = ConectarDB()
    print(pool)
    conexion1 = pool.obtenerConexion()
    print(conexion1)
    ConectarDB.liberarConexion(conexion1)
    print("Se ha liberado la conexion")
