from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///almacen.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# --- DEFINICIÓN DEL MODELO ---
class Product(db.Model):
    __tablename__ = "products"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)

    def __repr__(self):
        return f"Producto: {self.name} | Precio: {self.price} | Stock: {self.stock}"

# --- OPERACIONES CRUD ---

def init_db():
    with app.app_context():
        db.create_all()
        print("✅ Tablas creadas con éxito")

def insert_products():
    with app.app_context():
        p1 = Product(name="Teclado Mecánico", price=450, stock=15)
        p2 = Product(name="Monitor 24'", price=1200, stock=8)
        db.session.add_all([p1, p2])
        db.session.commit()
        print(" Productos insertados correctamente")

def query_products():
    with app.app_context():
        productos = Product.query.all()
        for item in productos:
            print(item)

def update_product():
    with app.app_context():
        # Actualizamos el producto con ID 1
        producto = Product.query.filter_by(id=1).first()
        if producto:
            producto.price = 400
            db.session.commit()
            print("El Producto ha sido actualizado")

def delete_product():
    with app.app_context():
        # Eliminamos el producto con ID 2
        producto = db.session.get(Product,2)
        if producto:
            db.session.delete(producto)
            db.session.commit()
            print("El Producto ha sido eliminado")

if __name__ == "__main__":
    init_db()
    insert_products()
    print("\n--- Lista Inicial ---")
    query_products()
    
    update_product()
    delete_product()
    
    print("\n--- Lista Final ---")
    query_products()