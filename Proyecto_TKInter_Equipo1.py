import tkinter as tk
from tkinter import messagebox
import random
import time


ventana = tk.Tk()
ventana.title('Cines Chaco')
ventana.geometry('800x800')

reloj = tk.Label(
    ventana,
    font=('arial', 10),
    bg='blue',
    fg='white',
    anchor='w' 
)
reloj.place(x=0, y=0, width=150, height=40)

def actualizar_hora():
    hora = time.strftime('%H:%M:%S')
    fecha = time.strftime('%d/%m/%Y')
    reloj.config(text=f'  {fecha}  |  {hora}')
    ventana.after(1000, actualizar_hora)

actualizar_hora()

#menu
barra_menu = tk.Menu(ventana)
ventana.config(menu=barra_menu)
menu_archivo = tk.Menu(barra_menu, tearoff=0)
menu_archivo.add_command(label='salir', command=ventana.quit)
barra_menu.add_cascade(label='Menu', menu=menu_archivo)

frame = tk.Frame(ventana)
frame.pack(padx=20, pady=20)

#datos del cliente
tk.Label(frame, text='Nombre y Apellido:').grid(row=0, column=0, sticky='w')
entrada_nombre = tk.Entry(frame, width=30)
entrada_nombre.grid(row=0, column=1, pady=5)

#ciudad
tk.Label(frame, text='Ciudad:').grid(row=1, column=0, sticky='w')
ciudades = ['Resistencia', 'Fontana', 'Saenz Peña']
ciudad_seleccion = tk.StringVar(value=ciudades[0])
menu_ciudad = tk.OptionMenu(frame, ciudad_seleccion, *ciudades)
menu_ciudad.grid(row=1, column=1, sticky='w', pady=5)


tk.Label(frame, text='Pelicula:').grid(row=2, column=0, sticky='w')
peliculas = ['Rapunzel', 'Deadpool 2', 'Joker 2', 'Superman', 'Venom 3', 'Infinity war', 'Sonic 3', 'Anabelle', 'Suicide squad']
pelicula_seleccion = tk.StringVar(value=peliculas[0])
menu_pelicula = tk.OptionMenu(frame, pelicula_seleccion, *peliculas)
menu_pelicula.grid(row=2, column=1, sticky='w', pady=5)

#horarios
tk.Label(frame, text='Horario:').grid(row=3, column=0, sticky='w')
horarios = ['14:15', '18:30', '22:15']
horario_seleccion = tk.StringVar(value=horarios[0])
menu_horario = tk.OptionMenu(frame, horario_seleccion, *horarios)
menu_horario.grid(row=3, column=1, sticky='w', pady=5)

#tickets
tk.Label(frame, text='Tickets:').grid(row=5, column=0, columnspan=2, pady=(20, 5))

marco_lista = tk.Frame(frame)
marco_lista.grid(row=6, column=0, columnspan=2)

scrollbar = tk.Scrollbar(marco_lista)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

lista_tickets = tk.Listbox(marco_lista, width=50, height=8, yscrollcommand=scrollbar.set)
lista_tickets.pack(side=tk.LEFT, fill=tk.BOTH)
scrollbar.config(command=lista_tickets.yview)

#peliculas
def generar_ticket():
    nombre = entrada_nombre.get().strip()
    if not nombre:
        messagebox.showwarning('atención', 'Ingrese su nombre y apellido')
        return
    
    ciudad = ciudad_seleccion.get()
    pelicula = pelicula_seleccion.get()
    horario = horario_seleccion.get()
    
    sala = random.randint(1, 5)
    fila = random.choice(['A', 'B', 'C', 'D', 'E'])
    asiento = random.randint(1, 12)
    butaca = f'{fila}{asiento}'
    
    ticket = f'{nombre} | {ciudad} | {pelicula} | {horario} | Sala {sala} | Butaca {butaca}'
    lista_tickets.insert(tk.END, ticket)
    entrada_nombre.delete(0, tk.END)

def eliminar_ticket():
    seleccion = lista_tickets.curselection()
    if seleccion:
        lista_tickets.delete(seleccion)
    else:
        messagebox.showinfo('Info', 'elija un ticket para eliminar')

#botones
tk.Button(frame, text='Generar Ticket', bg='green', fg='white', command=generar_ticket).grid(row=4, column=0, pady=10)
tk.Button(frame, text='Eliminar Ticket', bg='red', fg='white', command=eliminar_ticket).grid(row=4, column=1, pady=10)

ventana.mainloop()
