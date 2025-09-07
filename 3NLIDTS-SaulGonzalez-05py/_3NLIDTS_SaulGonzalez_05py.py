# -- coding: utf-8 --
import tkinter as tk
from tkinter import messagebox

### Definición de funciones
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)

def borrar_fun():
    limpiar_campos()

def guardar_valores():
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()

    genero = "Hombre" if var_genero.get() == 1 else "Mujer" if var_genero.get() == 2 else ""

    datos = (f"Nombres: {nombres}\n"
             f"Apellidos: {apellidos}\n"
             f"Edad: {edad} anios\n"
             f"Estatura: {estatura}\n"
             f"Telefono: {telefono}\n"
             f"Genero: {genero}")

    with open("302024Datos.txt", "w", encoding="utf-8") as archivo:
        archivo.write(datos + "\n\n")

    # Ventana emergente personalizada
    ventana_datos = tk.Toplevel(ventana)
    ventana_datos.title("Valores Registrados")
    ventana_datos.geometry("400x300")
    ventana_datos.configure(bg="#2C3E50")

    lblTitulo = tk.Label(ventana_datos, text="Valores Registrados", 
                         font=("Segoe UI", 14, "bold"), fg="white", bg="#2C3E50")
    lblTitulo.pack(pady=10)

    lblDatos = tk.Label(ventana_datos, text=datos, justify="left",
                        font=("Segoe UI", 11), fg="white", bg="#2C3E50")
    lblDatos.pack(padx=20, pady=10, anchor="w")

    btnCerrar = tk.Button(ventana_datos, text="Cerrar", bg="#3498DB", fg="white",
                          font=("Segoe UI", 10, "bold"), relief="flat", command=ventana_datos.destroy)
    btnCerrar.pack(pady=10)

    limpiar_campos()

### Creación de ventana
ventana = tk.Tk()
ventana.geometry("520x580")
ventana.title("Formulario V0.01")
ventana.configure(bg="#34495E")

# Crear variable para el RadioButton
var_genero = tk.IntVar()
var_genero.set(0)

### Estilos
label_style = {"font": ("Segoe UI", 11, "bold"), "fg": "white", "bg": "#34495E", "anchor": "w"}
entry_style = {"font": ("Segoe UI", 11), "bg": "#ECF0F1", "relief": "flat"}

### Layout con grid
ventana.columnconfigure(1, weight=1)

lblNombre = tk.Label(ventana, text="Nombre:", **label_style)
lblNombre.grid(row=0, column=0, padx=10, pady=10, sticky="w")
tbNombre = tk.Entry(ventana, **entry_style)
tbNombre.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

lblApellidos = tk.Label(ventana, text="Apellidos:", **label_style)
lblApellidos.grid(row=1, column=0, padx=10, pady=10, sticky="w")
tbApellidos = tk.Entry(ventana, **entry_style)
tbApellidos.grid(row=1, column=1, padx=10, pady=10, sticky="ew")

lblTelefono = tk.Label(ventana, text="Telefono:", **label_style)
lblTelefono.grid(row=2, column=0, padx=10, pady=10, sticky="w")
tbTelefono = tk.Entry(ventana, **entry_style)
tbTelefono.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

lblEdad = tk.Label(ventana, text="Edad:", **label_style)
lblEdad.grid(row=3, column=0, padx=10, pady=10, sticky="w")
tbEdad = tk.Entry(ventana, **entry_style)
tbEdad.grid(row=3, column=1, padx=10, pady=10, sticky="ew")

lblEstatura = tk.Label(ventana, text="Estatura:", **label_style)
lblEstatura.grid(row=4, column=0, padx=10, pady=10, sticky="w")
tbEstatura = tk.Entry(ventana, **entry_style)
tbEstatura.grid(row=4, column=1, padx=10, pady=10, sticky="ew")

lblGenero = tk.Label(ventana, text="Genero:", **label_style)
lblGenero.grid(row=5, column=0, padx=10, pady=10, sticky="w")

rbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1,
                          font=("Segoe UI", 10), bg="#34495E", fg="white", selectcolor="#2C3E50")
rbHombre.grid(row=5, column=1, sticky="w")

rbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2,
                         font=("Segoe UI", 10), bg="#34495E", fg="white", selectcolor="#2C3E50")
rbMujer.grid(row=6, column=1, sticky="w")

### Botones con estilo
btnBorrar = tk.Button(ventana, text="Borrar valores", command=borrar_fun,
                      bg="#E74C3C", fg="white", font=("Segoe UI", 11, "bold"), relief="flat")
btnBorrar.grid(row=7, column=0, padx=10, pady=20, sticky="ew")

btnGuardar = tk.Button(ventana, text="Guardar", command=guardar_valores,
                       bg="#27AE60", fg="white", font=("Segoe UI", 11, "bold"), relief="flat")
btnGuardar.grid(row=7, column=1, padx=10, pady=20, sticky="ew")

### Ejecución de ventana
ventana.mainloop()