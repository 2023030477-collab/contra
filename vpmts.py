import tkinter as tk
import secrets
from tkinter import messagebox

numeros = '1234567890'
Mayusculas = 'QWERTYUIOPASDFGHJKLÑZXCVBNM'
minusculas = 'qwertyuiopasdfghjklñzxcvbnm'
simbolos = '"!·$%&/()=?¿^*'
todos = numeros + Mayusculas + minusculas + simbolos


def leertexto():
    try:
        longitud = int(longContra.get())
        palabramag = palabra.get()

        if longitud < 12:
            messagebox.showerror(
                "Error",
                "La contraseña debe tener mínimo 12 caracteres",
            )
            return

        if len(palabramag) > longitud:
            messagebox.showerror(
                "Error",
                "La palabra es más larga que la contraseña",
            )
            return

        resultado = crearcontra(longitud, palabramag)
        labelcontra.config(text=resultado)
    except ValueError:
        messagebox.showerror(
            "Error",
            "Debes introducir un número válido",
        )


def crearcontra(largocontra, palabramag):
    opciones = []
    for _ in range(3):
        contraseña = []
        sincon = largocontra - len(palabramag)
        for _ in range(sincon):
            caracter = secrets.choice(todos)
            contraseña.append(caracter)
        lista = list(palabramag) + contraseña
        secrets.SystemRandom().shuffle(lista)
        opciones.append(''.join(lista))
    return '\n'.join(opciones)


ventana = tk.Tk()
ventana.title("Contraseñas seguras")
ventana.geometry("400x300")

tk.Label(
    ventana,
    text="¿De cuánta longitud quieres tu contraseña?\nMin 12 caracteres",
).pack()
longContra = tk.Entry(ventana)
longContra.pack()

tk.Label(
    ventana,
    text="¿Qué palabra quieres dentro de la contraseña?",
).pack()
palabra = tk.Entry(ventana)
palabra.pack()

tk.Button(ventana, text="Aceptar", command=leertexto).pack()

labelcontra = tk.Label(ventana, text="", justify="left")
labelcontra.pack()

ventana.mainloop()
