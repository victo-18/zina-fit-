from flask import Flask, render_template, url_for, redirect

from Manejo_flask.cliente import Cliente
from Manejo_flask.cliente_dao import ClienteDao
from Manejo_flask.cliente_forma import ClienteForma

# Crear la variable app
app = Flask(__name__, template_folder='template')
titulo_app = "Zona Fit (GYM)"
theme = "dark"
# Definicion de la clave secreta
app.config['SECRET_KEY'] = 'llave_secreta'


# Definicion de las rutas para el manejo de formulario
@app.route('/')  # Rura de la url
@app.route('/index.html')
def inicio():
    app.logger.debug('Entramos al path del rauter de flask')
    # Recuperar los clientes de la base de datos
    clientes_db = ClienteDao.seleccionar()
    # Creamos un objecto cliente vacio
    cliente = Cliente()
    # Creamos un objecto cliente forma y le pasamos el objecto cliente
    cliente_forma = ClienteForma(obj=cliente)
    return render_template('index.html', titulo=titulo_app, theme=theme, clientes=clientes_db, forma=cliente_forma)


# Definicion de la ruta para guardar un cliente
@app.route('/guardar', methods=['POST'])
def guardar():
    # creamos un objeto vacion de tipo cliente
    cliente = Cliente()
    cliente_forma = ClienteForma(obj=cliente)
    # Validar el formulario
    if cliente_forma.validate_on_submit():
        # Llenamos los campos con los datos del formulario
        cliente_forma.populate_obj(cliente)
        if not cliente.id:
            # Insertar los datos en la base de datos
            ClienteDao.isertarUsuario(cliente)
        else:
            ClienteDao.actualizarCliente(cliente)
        # Redirecionamos al metodo inicio
        return redirect(url_for('inicio'))


# Ruta para limpiar el formulario
@app.route('/limpiar')
def limpiar():
    return redirect(url_for('inicio'))


# Metodo para la edicion de un cliente
@app.route('/editar/<int:id>', methods=['GET', 'POST'])
def editar(id):
    cliente = ClienteDao.selecionar_id(id)
    cliente_forma = ClienteForma(obj=cliente)
    # Recuperal el listado de clientes
    clientes_db = ClienteDao.seleccionar()
    return render_template('index.html', titulo=titulo_app, theme=theme, clientes=clientes_db, forma=cliente_forma)


# Metodo para eliminar un registro
@app.route('/eliminar/<int:id>', methods=['GET', 'POST'])
def eliminar(id):
    # eliminar el cliente
    cliente = ClienteDao.eliminarCliente(id)
    # Redireccionar al metodo de inicio
    return redirect(url_for('inicio'))


# Bloque de prueba
if __name__ == '__main__':
    app.run(debug=True)
