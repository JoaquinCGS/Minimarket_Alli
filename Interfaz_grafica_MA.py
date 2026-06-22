import tkinter as tk
from tkinter import messagebox, ttk

class SistemaAlli:
    def __init__(self, root):
        self.root = root
        self.root.title("Minimarket Alli - Gestión Profesional")
        self.root.geometry("600x500")
        self.root.configure(bg="#f0f0f0")

        self.inventario = {"Pan": 50, "Leche": 20, "Harina": 30, "Aceite": 15}
        self.ventas_totales = 0.0

        style = ttk.Style()
        style.configure("TButton", font=("Arial", 10, "bold"), padding=5)
        style.configure("TLabel", background="#f0f0f0", font=("Arial", 10))

        self.lbl_titulo = tk.Label(root, text="MINIMARKET ALLI", font=("Arial", 18, "bold"), bg="#2c3e50", fg="white", pady=10)
        self.lbl_titulo.pack(fill=tk.X)

        frame_ops = tk.LabelFrame(root, text=" Operaciones Diarias ", bg="#f0f0f0", padx=10, pady=10)
        frame_ops.pack(padx=20, pady=10, fill=tk.X)

        tk.Label(frame_ops, text="Producto:", bg="#f0f0f0").grid(row=0, column=0, sticky="w")
        self.ent_producto = ttk.Entry(frame_ops)
        self.ent_producto.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_ops, text="Cantidad:", bg="#f0f0f0").grid(row=1, column=0, sticky="w")
        self.ent_cantidad = ttk.Entry(frame_ops)
        self.ent_cantidad.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame_ops, text="Precio unitario ($):", bg="#f0f0f0").grid(row=2, column=0, sticky="w")
        self.ent_precio = ttk.Entry(frame_ops)
        self.ent_precio.grid(row=2, column=1, padx=5, pady=5)

        
        btn_venta = tk.Button(frame_ops, text="Registrar Venta", bg="#27ae60", fg="white", command=self.registrar_venta)
        btn_venta.grid(row=0, column=2, padx=10, pady=2, sticky="nsew")

        btn_stock = tk.Button(frame_ops, text="Reponer Stock", bg="#2980b9", fg="white", command=self.reponer_stock)
        btn_stock.grid(row=1, column=2, padx=10, pady=2, sticky="nsew")

        btn_ver_stock = tk.Button(frame_ops, text="Ver Inventario", bg="#8e44ad", fg="white", command=self.ver_inventario)
        btn_ver_stock.grid(row=2, column=2, padx=10, pady=2, sticky="nsew")

        frame_view = tk.Frame(root, bg="#f0f0f0")
        frame_view.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

        self.txt_monitor = tk.Text(frame_view, height=8, font=("Courier", 10))
        self.txt_monitor.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(frame_view, command=self.txt_monitor.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.txt_monitor.config(yscrollcommand=scrollbar.set)

        self.lbl_caja = tk.Label(root, text="Caja actual: $0.0", font=("Arial", 12, "bold"), bg="#f1c40f", pady=5)
        self.lbl_caja.pack(fill=tk.X, side=tk.BOTTOM)

        self.actualizar_monitor("Bienvenido al Sistema Alli. Listo para operar.")


    def registrar_venta(self):
        try:
            prod = self.ent_producto.get().capitalize()
            cant = int(self.ent_cantidad.get())
            precio = float(self.ent_precio.get())

            if prod in self.inventario:
                if self.inventario[prod] >= cant:
                    self.inventario[prod] -= cant
                    total_venta = cant * precio
                    self.ventas_totales += total_venta
                    self.actualizar_monitor(f"VENTA: {cant} {prod} | Total: ${total_venta}")
                    self.lbl_caja.config(text=f"Caja actual: ${self.ventas_totales}")
                    self.limpiar_entradas()
                else:
                    messagebox.showwarning("Stock Insuficiente", f"Solo quedan {self.inventario[prod]} unidades de {prod}.")
            else:
                messagebox.showerror("Error", "El producto no existe en inventario.")
        except ValueError:
            messagebox.showerror("Datos inválidos", "Asegúrate de ingresar números en cantidad y precio.")

    def reponer_stock(self):
        try:
            prod = self.ent_producto.get().capitalize()
            cant = int(self.ent_cantidad.get())
            
            self.inventario[prod] = self.inventario.get(prod, 0) + cant
            self.actualizar_monitor(f"REPOSICIÓN: +{cant} unidades de {prod}")
            self.limpiar_entradas()
        except ValueError:
            messagebox.showerror("Error", "Ingresa una cantidad válida.")

    def ver_inventario(self):
        # Función dedicada para listar el stock actual en el monitor
        self.txt_monitor.insert(tk.END, "\n>>> REPORTE DE INVENTARIO DISPONIBLE <<<\n")
        for producto, cantidad in self.inventario.items():
            self.txt_monitor.insert(tk.END, f"    - {producto}: {cantidad} unidades\n")
        self.txt_monitor.insert(tk.END, "-"*40 + "\n")
        self.txt_monitor.see(tk.END)

    def actualizar_monitor(self, mensaje):
        self.txt_monitor.insert(tk.END, f"> {mensaje}\n")
        self.txt_monitor.insert(tk.END, "-"*40 + "\n")
        self.txt_monitor.see(tk.END)

    def limpiar_entradas(self):
        self.ent_producto.delete(0, tk.END)
        self.ent_cantidad.delete(0, tk.END)
        self.ent_precio.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaAlli(root)
    root.mainloop()