import tkinter as tk
from tkinter import messagebox, ttk

class SistemaAlli:
    def __init__(self, root):
        self.root = root
        self.root.title("Minimarket Alli - Gestión Profesional v2.0")
        self.root.geometry("650x550")
        self.root.configure(bg="#f0f0f0")

        # Base de datos simulada
        self.inventario = {"Pan": 50, "Leche": 20, "Harina": 30, "Aceite": 15}
        self.ventas_totales = 0.0

        style = ttk.Style()
        style.configure("TButton", font=("Arial", 10, "bold"), padding=5)
        style.configure("TLabel", background="#f0f0f0", font=("Arial", 10))

        self.lbl_titulo = tk.Label(root, text="MINIMARKET ALLI", font=("Arial", 18, "bold"), bg="#2c3e50", fg="white", pady=10)
        self.lbl_titulo.pack(fill=tk.X)

        # pestañas de los modulos
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(padx=20, pady=10, fill=tk.BOTH, expand=True)

        self.tab_ventas = tk.Frame(self.notebook, bg="#f0f0f0")
        self.tab_inventario = tk.Frame(self.notebook, bg="#f0f0f0")

        self.notebook.add(self.tab_ventas, text="🛒 Módulo de Ventas")
        self.notebook.add(self.tab_inventario, text="📦 Módulo de Inventario")

        self.setup_modulo_ventas()
        self.setup_modulo_inventario()

        # monitor global
        frame_view = tk.Frame(root, bg="#f0f0f0")
        frame_view.pack(padx=20, pady=5, fill=tk.BOTH, expand=True)

        self.txt_monitor = tk.Text(frame_view, height=8, font=("Courier", 10))
        self.txt_monitor.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(frame_view, command=self.txt_monitor.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.txt_monitor.config(yscrollcommand=scrollbar.set)

        self.lbl_caja = tk.Label(root, text="Caja actual: $0.0", font=("Arial", 12, "bold"), bg="#f1c40f", pady=5)
        self.lbl_caja.pack(fill=tk.X, side=tk.BOTTOM)

        # Mensaje inicial y bloqueo de seguridad del monitor
        self.txt_monitor.insert(tk.END, "> Bienvenido al Sistema Alli v2.0. Módulos cargados.\n")
        self.txt_monitor.insert(tk.END, "-"*40 + "\n")
        self.txt_monitor.config(state=tk.DISABLED)

    # Modulo de ventas, lo hicimos responsive para que se adapte a diferentes tamaños de ventana, con botones más grandes y mejor organización. Además, se agregó validación de datos y mensajes claros para el usuario.
    def setup_modulo_ventas(self):
        frame_ops = tk.LabelFrame(self.tab_ventas, text=" Operaciones de Caja ", bg="#f0f0f0", padx=10, pady=10)
        frame_ops.pack(padx=10, pady=10, fill=tk.X)

        frame_ops.columnconfigure(1, weight=1)
        frame_ops.columnconfigure(2, weight=1)

        tk.Label(frame_ops, text="Producto:", bg="#f0f0f0").grid(row=0, column=0, sticky="w")
        self.ent_producto_venta = ttk.Entry(frame_ops)
        self.ent_producto_venta.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        tk.Label(frame_ops, text="Cantidad:", bg="#f0f0f0").grid(row=1, column=0, sticky="w")
        self.ent_cantidad_venta = ttk.Entry(frame_ops)
        self.ent_cantidad_venta.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        tk.Label(frame_ops, text="Precio unitario ($):", bg="#f0f0f0").grid(row=2, column=0, sticky="w")
        self.ent_precio_venta = ttk.Entry(frame_ops)
        self.ent_precio_venta.grid(row=2, column=1, padx=5, pady=5, sticky="ew")

        btn_venta = tk.Button(frame_ops, text="Registrar Venta", bg="#27ae60", fg="white", command=self.registrar_venta)
        btn_venta.grid(row=0, column=2, rowspan=3, padx=20, pady=2, sticky="nsew")

    def registrar_venta(self):
        try:
            prod = self.ent_producto_venta.get().capitalize()
            cant = int(self.ent_cantidad_venta.get())
            precio = float(self.ent_precio_venta.get())

            if prod in self.inventario:
                if self.inventario[prod] >= cant:
                    self.inventario[prod] -= cant
                    total_venta = cant * precio
                    self.ventas_totales += total_venta
                    self.actualizar_monitor(f"VENTA: {cant} {prod} | Total: ${total_venta}")
                    self.lbl_caja.config(text=f"Caja actual: ${self.ventas_totales}")
                    self.limpiar_entradas(self.ent_producto_venta, self.ent_cantidad_venta, self.ent_precio_venta)
                else:
                    messagebox.showwarning("Stock Insuficiente", f"Solo quedan {self.inventario[prod]} unidades de {prod}.")
            else:
                messagebox.showerror("Error", "El producto no existe en inventario.")
        except ValueError:
            messagebox.showerror("Datos inválidos", "Asegúrate de ingresar números en cantidad y precio.")

    # Modulo de inventario, también se hizo responsive y se agregaron funcionalidades para gestionar el stock de manera eficiente, con mensajes claros y validación de datos.
    def setup_modulo_inventario(self):
        frame_inv = tk.LabelFrame(self.tab_inventario, text=" Gestión de Catálogo ", bg="#f0f0f0", padx=10, pady=10)
        frame_inv.pack(padx=10, pady=10, fill=tk.X)

        frame_inv.columnconfigure(1, weight=1)
        frame_inv.columnconfigure(2, weight=1)

        tk.Label(frame_inv, text="Nuevo Producto:", bg="#f0f0f0").grid(row=0, column=0, sticky="w")
        self.ent_nuevo_prod = ttk.Entry(frame_inv)
        self.ent_nuevo_prod.grid(row=0, column=1, padx=5, pady=5, sticky="ew")

        tk.Label(frame_inv, text="Stock Inicial/Reponer:", bg="#f0f0f0").grid(row=1, column=0, sticky="w")
        self.ent_nuevo_stock = ttk.Entry(frame_inv)
        self.ent_nuevo_stock.grid(row=1, column=1, padx=5, pady=5, sticky="ew")

        btn_registrar = tk.Button(frame_inv, text="Añadir/Reponer", bg="#2980b9", fg="white", command=self.gestionar_stock)
        btn_registrar.grid(row=0, column=2, padx=10, pady=2, sticky="ew")

        btn_ver_stock = tk.Button(frame_inv, text="Listar Inventario", bg="#8e44ad", fg="white", command=self.ver_inventario)
        btn_ver_stock.grid(row=1, column=2, padx=10, pady=2, sticky="ew")

        btn_reporte = tk.Button(frame_inv, text="Reporte Stock Crítico", bg="#e74c3c", fg="white", command=self.reporte_critico)
        btn_reporte.grid(row=2, column=2, padx=10, pady=2, sticky="ew")

    def gestionar_stock(self):
        try:
            prod = self.ent_nuevo_prod.get().capitalize()
            cant = int(self.ent_nuevo_stock.get())
            
            if not prod:
                raise ValueError
                
            if prod in self.inventario:
                self.inventario[prod] += cant
                self.actualizar_monitor(f"REPOSICIÓN: +{cant} unidades de {prod}")
            else:
                self.inventario[prod] = cant
                self.actualizar_monitor(f"NUEVO REGISTRO: {prod} creado con {cant} unidades.")
                
            self.limpiar_entradas(self.ent_nuevo_prod, self.ent_nuevo_stock)
        except ValueError:
            messagebox.showerror("Error", "Ingresa un nombre válido y una cantidad numérica.")

    def ver_inventario(self):
        self.txt_monitor.config(state=tk.NORMAL)
        self.txt_monitor.insert(tk.END, "\n>>> CATÁLOGO COMPLETO <<<\n")
        for producto, cantidad in self.inventario.items():
            self.txt_monitor.insert(tk.END, f"    - {producto}: {cantidad} unidades\n")
        self.txt_monitor.insert(tk.END, "-"*40 + "\n")
        self.txt_monitor.see(tk.END)
        self.txt_monitor.config(state=tk.DISABLED)

    def reporte_critico(self):
        self.txt_monitor.config(state=tk.NORMAL)
        self.txt_monitor.insert(tk.END, "\n>>> ALERTA: STOCK CRÍTICO (Menos de 20 un.) <<<\n")
        hay_criticos = False
        for producto, cantidad in self.inventario.items():
            if cantidad < 20:
                self.txt_monitor.insert(tk.END, f" [!] {producto}: Solo quedan {cantidad} unidades\n")
                hay_criticos = True
                
        if not hay_criticos:
            self.txt_monitor.insert(tk.END, " Todo el stock está en niveles óptimos.\n")
        
        self.txt_monitor.insert(tk.END, "-"*40 + "\n")
        self.txt_monitor.see(tk.END)
        self.txt_monitor.config(state=tk.DISABLED)

    # Utilidades comunes para actualizar el monitor y limpiar entradas, para mantener el código organizado y evitar repetición.
    def actualizar_monitor(self, mensaje):
        self.txt_monitor.config(state=tk.NORMAL) # Desbloquea para escribir
        self.txt_monitor.insert(tk.END, f"> {mensaje}\n")
        self.txt_monitor.insert(tk.END, "-"*40 + "\n")
        self.txt_monitor.see(tk.END)
        self.txt_monitor.config(state=tk.DISABLED) # Vuelve a bloquear

    def limpiar_entradas(self, *entradas):
        for ent in entradas:
            ent.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    app = SistemaAlli(root)
    root.mainloop()