import tkinter as tk
from tkinter import ttk, messagebox

from product import Product
from product_manager import ProductManager


class ProductForm:
    def __init__(self):
        self.manager = ProductManager()

        self.root = tk.Tk()
        self.root.title("Sales Management System")
        self.root.geometry("900x520")
        self.root.configure(bg="#c8d6cf")

        self.create_input_frame()
        self.create_table()
        self.refresh()

        self.root.mainloop()

    # ================= UI =================
    def create_input_frame(self):
        frame = tk.LabelFrame(
            self.root,
            text="Product Information",
            bg="#c8d6cf",
            fg="green",
            font=("Arial", 10, "bold")
        )
        frame.place(x=20, y=20, width=860, height=200)

        tk.Label(frame, text="Product ID", bg="#c8d6cf").grid(row=0, column=0, padx=10, pady=5)
        tk.Label(frame, text="Product Name", bg="#c8d6cf").grid(row=1, column=0, padx=10, pady=5)
        tk.Label(frame, text="Price", bg="#c8d6cf").grid(row=0, column=2, padx=10, pady=5)
        tk.Label(frame, text="Quantity", bg="#c8d6cf").grid(row=1, column=2, padx=10, pady=5)
        tk.Label(frame, text="Search Name", bg="#c8d6cf").grid(row=3, column=0)

        self.txt_id = tk.Entry(frame)
        self.txt_name = tk.Entry(frame)
        self.txt_price = tk.Entry(frame)
        self.txt_qty = tk.Entry(frame)
        self.txt_search = tk.Entry(frame)

        self.txt_id.grid(row=0, column=1)
        self.txt_name.grid(row=1, column=1)
        self.txt_price.grid(row=0, column=3)
        self.txt_qty.grid(row=1, column=3)
        self.txt_search.grid(row=3, column=1)

        tk.Button(frame, text="Add", width=10, command=self.add).grid(row=2, column=0, pady=10)
        tk.Button(frame, text="Update", width=10, command=self.update).grid(row=2, column=1)
        tk.Button(frame, text="Delete", width=10, command=self.delete).grid(row=2, column=2)
        tk.Button(frame, text="Clear", width=10, command=self.clear).grid(row=2, column=3)
        tk.Button(frame, text="Search", width=10, command=self.search).grid(row=3, column=2)

    def create_table(self):
        frame = tk.Frame(self.root)
        frame.place(x=20, y=240, width=860, height=250)

        self.tree = ttk.Treeview(
            frame,
            columns=("id", "name", "price", "qty"),
            show="headings"
        )
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("price", text="Price")
        self.tree.heading("qty", text="Quantity")

        self.tree.pack(fill=tk.BOTH, expand=True)
        self.tree.bind("<<TreeviewSelect>>", self.select_row)

    # ================= FUNCTIONS =================
    def validate(self):
        if not self.txt_id.get() or not self.txt_name.get():
            return False
        try:
            float(self.txt_price.get())
            int(self.txt_qty.get())
            return True
        except:
            return False

    def add(self):
        if not self.validate():
            messagebox.showerror("Error", "Invalid data")
            return

        product = Product(
            self.txt_id.get(),
            self.txt_name.get(),
            float(self.txt_price.get()),
            int(self.txt_qty.get())
        )

        try:
            self.manager.add_product(product)
            self.refresh()
            self.clear()
            messagebox.showinfo("Success", "Product added successfully")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def update(self):
        if not self.validate():
            messagebox.showerror("Error", "Invalid data")
            return

        product = Product(
            self.txt_id.get(),
            self.txt_name.get(),
            float(self.txt_price.get()),
            int(self.txt_qty.get())
        )

        try:
            self.manager.update_product(product)
            self.refresh()
            self.clear()
            messagebox.showinfo("Success", "Product updated successfully")
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def delete(self):
        pid = self.txt_id.get()
        if not pid:
            messagebox.showerror("Error", "Enter Product ID")
            return

        if self.manager.delete_product(pid):
            self.refresh()
            self.clear()
            messagebox.showinfo("Deleted", "Product deleted")
        else:
            messagebox.showerror("Error", "Product not found")

    def refresh(self):
        for i in self.tree.get_children():
            self.tree.delete(i)

        products = self.manager.get_all_products()
        for p in products:
            self.tree.insert("", "end", values=(
                p.product_id,
                p.name,
                p.price,
                p.quantity
            ))

    def select_row(self, event):
        item = self.tree.focus()
        if not item:
            return

        values = self.tree.item(item, "values")

        self.clear()
        self.txt_id.insert(0, values[0])
        self.txt_name.insert(0, values[1])
        self.txt_price.insert(0, values[2])
        self.txt_qty.insert(0, values[3])

    def clear(self):
        for e in [self.txt_id, self.txt_name, self.txt_price, self.txt_qty]:
            e.delete(0, tk.END)
    def search(self):
        keyword = self.txt_search.get()
        products = self.manager.search_products(keyword)

        for i in self.tree.get_children():
            self.tree.delete(i)

        for p in products:
            self.tree.insert("", "end", values=(
                p.product_id,
                p.name,
                p.price,
                p.quantity
        ))

       
# ================= RUN =================
ProductForm()
