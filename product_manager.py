from product import Product
from db import get_connection

class ProductManager:

    def add_product(self, product):
        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO products (product_id, name, price, quantity)
        VALUES (%s, %s, %s, %s)
        """
        cursor.execute(sql, (
            product.product_id,
            product.name,
            product.price,
            product.quantity
        ))

        conn.commit()
        cursor.close()
        conn.close()

    def update_product(self, product):
        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        UPDATE products
        SET name=%s, price=%s, quantity=%s
        WHERE product_id=%s
        """
        cursor.execute(sql, (
            product.name,
            product.price,
            product.quantity,
            product.product_id
        ))

        conn.commit()
        affected = cursor.rowcount

        cursor.close()
        conn.close()
        return affected > 0

    def delete_product(self, product_id):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM products WHERE product_id=%s",
            (product_id,)
        )

        conn.commit()
        affected = cursor.rowcount

        cursor.close()
        conn.close()
        return affected > 0

    def get_all_products(self):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM products")
        rows = cursor.fetchall()

        products = []
        for r in rows:
            products.append(Product(r[0], r[1], r[2], r[3]))

        cursor.close()
        conn.close()
        return products

    def search_products(self, keyword):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM products WHERE name LIKE %s",
            (f"%{keyword}%",)
        )
        rows = cursor.fetchall()

        products = []
        for r in rows:
            products.append(Product(r[0], r[1], r[2], r[3]))

        cursor.close()
        conn.close()
        return products
