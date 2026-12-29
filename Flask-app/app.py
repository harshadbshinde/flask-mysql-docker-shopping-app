
from flask import Flask, render_template, redirect, url_for, session, request, flash
import mysql.connector
import os

app = Flask(__name__)

app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY", "dev-secret-change-this"
)


def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST", "mysql-db"),
        user=os.environ.get("DB_USER", "harshad"),
        password=os.environ.get("DB_PASSWORD", "harshad123"),
        database=os.environ.get("DB_NAME", "shopping_db"),
        port=3306
    )


@app.route("/")
def index():
    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()

    cursor.close()
    db.close()

    return render_template("index.html", products=products)


@app.route("/add-to-cart/<int:product_id>")
def add_to_cart(product_id):

    db = get_db_connection()
    cursor = db.cursor()

    cursor.execute(
        "SELECT id FROM products WHERE id = %s",
        (product_id,)
    )

    product = cursor.fetchone()

    cursor.close()
    db.close()

    if product:
        cart = session.get("cart", {})
        key = str(product_id)

        cart[key] = cart.get(key, 0) + 1

        session["cart"] = cart
        flash("Product added to cart successfully!")

    return redirect(url_for("index"))


@app.route("/cart")
def cart():

    cart_data = session.get("cart", {})
    cart_items = []
    total = 0

    if cart_data:

        db = get_db_connection()
        cursor = db.cursor(dictionary=True)

        ids = [int(pid) for pid in cart_data.keys()]
        placeholders = ",".join(["%s"] * len(ids))

        cursor.execute(
            f"SELECT * FROM products WHERE id IN ({placeholders})",
            tuple(ids)
        )

        products = cursor.fetchall()

        for product in products:

            quantity = cart_data[str(product["id"])]
            subtotal = float(product["price"]) * quantity

            product["quantity"] = quantity
            product["subtotal"] = subtotal

            cart_items.append(product)
            total += subtotal

        cursor.close()
        db.close()

    return render_template(
        "cart.html",
        cart_items=cart_items,
        total=total
    )


@app.route("/remove-from-cart/<int:product_id>")
def remove_from_cart(product_id):

    cart_data = session.get("cart", {})

    cart_data.pop(str(product_id), None)

    session["cart"] = cart_data

    return redirect(url_for("cart"))


@app.route("/checkout", methods=["GET", "POST"])
def checkout():

    cart_data = session.get("cart", {})

    if not cart_data:
        flash("Your cart is empty!")
        return redirect(url_for("index"))

    if request.method == "POST":

        customer_name = request.form["customer_name"]
        email = request.form["email"]

        db = get_db_connection()
        cursor = db.cursor(dictionary=True)

        try:

            ids = [int(pid) for pid in cart_data.keys()]
            placeholders = ",".join(["%s"] * len(ids))

            cursor.execute(
                f"SELECT * FROM products WHERE id IN ({placeholders})",
                tuple(ids)
            )

            products = cursor.fetchall()

            total = sum(
                float(product["price"]) * cart_data[str(product["id"])]
                for product in products
            )

            cursor.execute(
                """INSERT INTO orders
                (customer_name, email, total_amount)
                VALUES (%s, %s, %s)""",
                (customer_name, email, total)
            )

            order_id = cursor.lastrowid

            for product in products:

                quantity = cart_data[str(product["id"])]

                cursor.execute(
                    """INSERT INTO order_items
                    (order_id, product_id, quantity, price)
                    VALUES (%s, %s, %s, %s)""",
                    (
                        order_id,
                        product["id"],
                        quantity,
                        product["price"]
                    )
                )

            db.commit()

            session["cart"] = {}

            flash("Your order has been placed successfully!")

            return redirect(url_for("index"))

        except Exception:
            db.rollback()
            flash("Unable to place order. Please try again.")
            return redirect(url_for("checkout"))

        finally:
            cursor.close()
            db.close()

    return render_template("checkout.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
