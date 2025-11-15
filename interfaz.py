import tkinder as tk
from loging import iniciar seccion
def verificar_credenciales():
    correo = entry_correo.get()
    contraseña = entry_contraseña.get()
    acceso valido = iniciar_seccion(correo, contraseña)
    if acceso_valido:
        messagebox.showinfo("inicio de seccion", "Acceso concedido.Bienvenido")
    else:
        messagebox.showerror("inicio de seccion", "Error.Credenciales incorrectas")
        ventana = tk.Tk()
        ventana.title("Inicio de seccion")
        ventana.geometry("300x200")
        tk.Label(ventana, text="Correo:").pack(pady=5)
        entry_correo = tk.Entry(ventana, with=30)
        entry_correo.pack()
        tk.Label(ventana, text="Contraseña:").pack(pady=5)
        entry_contraseña = tk.Entry(ventana, show="*", width=30)
        entry_contraseña.pack()
        tk.Button(ventana, text="Iniciar seccion", command=verificar_credenciales).pack(pady=15)
        ventana.mainloop()
