import tkinter as tk
from tkinter import messagebox

# Funciones de Lógica
def añadir_tarea(event=None):
    tarea = entrada_tarea.get()
    if tarea != "":
        lista_tareas.insert(tk.END, tarea)
        entrada_tarea.delete(0, tk.END)
    else:
        messagebox.showwarning("Atención", "Escribe una tarea primero.")

def marcar_completada():
    try:
        index = lista_tareas.curselection()[0]
        tarea = lista_tareas.get(index)
        # Cambiamos el texto para reflejar que está completada
        lista_tareas.delete(index)
        lista_tareas.insert(index, f"✔ {tarea}")
        lista_tareas.itemconfig(index, fg="gray")
    except IndexError:
        messagebox.showwarning("Atención", "Selecciona una tarea de la lista.")

def eliminar_tarea():
    try:
        index = lista_tareas.curselection()[0]
        lista_tareas.delete(index)
    except IndexError:
        messagebox.showwarning("Atención", "Selecciona la tarea que deseas eliminar.")

# Configuración de la Ventana Principal
ventana = tk.Tk()
ventana.title("Mi Lista de Tareas")
ventana.geometry("300x350")

# 3Interfaz Gráfica (Widgets)Campo de entrada
entrada_tarea = tk.Entry(ventana, font=("Arial", 12))
entrada_tarea.pack(pady=10, padx=20, fill=tk.X)

#Evento de teclado: Presionar Enter para añadir
entrada_tarea.bind('<Return>', añadir_tarea)

# Botones
btn_añadir = tk.Button(ventana, text="Añadir Tarea", command=añadir_tarea, bg="#d4edda")
btn_añadir.pack(pady=5)

btn_completar = tk.Button(ventana, text="Marcar como Completada", command=marcar_completada, bg="#fff3cd")
btn_completar.pack(pady=5)

btn_eliminar = tk.Button(ventana, text="Eliminar Tarea", command=eliminar_tarea, bg="#f8d7da")
btn_eliminar.pack(pady=5)

# Componente de Lista (Listbox)
lista_tareas = tk.Listbox(ventana, font=("Arial", 12), width=40, height=10)
lista_tareas.pack(pady=10, padx=20)

# Opcional: Doble clic para marcar como completada
lista_tareas.bind('<Double-Button-1>', lambda e: marcar_completada())

# Ejecutar la aplicación
ventana.mainloop()