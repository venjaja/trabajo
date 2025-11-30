import tkinter as tk
from vistas.inventario import v_inventario
from vistas.productos import v_productos


# main = ventana principal y sus pestañas
def main():
    root = tk.Tk()
    root.geometry('1380x600')
    root.title('TkinterHUB')
    # cambia el color al seleccionar y el cambio de página
    def cambiar(indicador, pagina):
        for child in opciones.winfo_children():
            if isinstance(child, tk.Label):
                child['bg'] = 'SystemButtonFace'
            indicador['bg'] = '#0097e8'
        # destruye la ventana anterior y carga la nueva 
        for frames in ventana.winfo_children():
            frames.destroy()
            ventana.update()

        pagina()  

    opciones = tk.Frame(root, bg="#B3B3B3")   

    # BOONES PESTAÑAS

    # INVENTARIO

    b_usuario = tk.Button(opciones, text='Inventario', font=('Arial',13) ,
                     bd=0, fg='#0097e8', activebackground='#0097e8',
                     command=lambda: cambiar(indicador=indicador_u,
                                             pagina=lambda: v_inventario(ventana)))

    b_usuario.place(x=0, y=0, width=125)

    indicador_u = tk.Label(opciones, bg='#0097e8')
    indicador_u.place(x=22, y= 30, width=80, height=2)

    # PRODUCTOS

    b_depa = tk.Button(opciones, text='Productos', font=('Arial',13) ,
                     bd=0, fg='#0097e8', activebackground='#0097e8',
                     command=lambda: cambiar(indicador=indicador_d,
                                             pagina=lambda: v_productos(ventana)))

    b_depa.place(x=125, y=0, width=125)

    indicador_d = tk.Label(opciones)
    indicador_d.place(x=147, y= 30, width=80, height=2)

    def cerrar_sesion():
        root.destroy()                                              # destruimos ventana principal                                                    
    

    tk.Button(
        opciones,                           # donde
        text='Cerrar Sesión',                    # texto
        bg = 'red',                           # color de fondo
        fg = 'white',                            # color de las letras
        activebackground = 'blue',               # color al presionar 
        relief= 'flat',                          # sin relieve
        command=cerrar_sesion,                   # funcion
        width=12                                 # tamaño (ancho)
    ).pack(side=tk.RIGHT)    



    opciones.pack(pady=5)
    opciones.pack_propagate(False)
    opciones.configure(width=1380, height=35)


    ventana = tk.Frame(root)
    ventana.pack(fill=tk.BOTH, expand=True)

    root.mainloop()
