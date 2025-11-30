import tkinter as tk
from tkinter import ttk
from bd import conectar


def v_productos(contenedor_padre):

    frame_productos = tk.Frame(contenedor_padre)

    # creamos tabla q muestra usuarios
    tabla = ttk.Treeview(
        frame_productos,
        columns=('Id','Nombre','Gerente'),
        show='headings'
    )

    for columna in ('Id','Nombre','Gerente'):
        tabla.heading(columna, text=columna)

    # mostramos la tabla ocupando todo el ancho 
    tabla.pack(fill=tk.BOTH, expand=True)

    # FUNCIONES

    def cargar():
        # limpiar la tabla o filas de la tabla
        for fila in tabla.get_children():
            tabla.delete(fila)

        # conectar a la base de datos
        conexion = conectar()
        cursor = conexion.cursor()

        # crear la consulta sql para consultar  los datos
        cursor.execute('SELECT * FROM productos')

        # insertamos cada fila de la consulta en la tabla 
        for fila in cursor.fetchall():
            tabla.insert("",tk.END,values=fila)

    cargar()

    def agregar():
        def guardar():
            conexion = conectar()
            cursor = conexion.cursor()

            # creamos la consulta
            cursor.execute(
                'INSERT INTO productos (nombre_dep, nombre_gerente) VALUES (%s,%s)',
                (entrada_nombre.get(),entrada_gerente.get())
            )

            # guardamos los cambios 
            conexion.commit()
            conexion.close()

            #destruimos ventana agregar
            ventana_agregar.destroy()

            # actual 
            cargar()

        # creamos ventana para agregar nuevos usuarios 
        ventana_agregar = tk.Toplevel(contenedor_padre, bg='#6278E5')
        ventana_agregar.title('Agregar productos')
        ventana_agregar.geometry('220x140')


        form_d = tk.Frame(ventana_agregar, bg='white')
        form_d.pack()

        # creamos los campos para ingresar nuevos usuarios
        entrada_nombre = tk.Entry(form_d)
        entrada_gerente = tk.Entry(form_d)

        # etiquetas para los campos 
        tk.Label(form_d, text="Nombre", bg='white').pack()
        entrada_nombre.pack()

        tk.Label(form_d, text="Gerente", bg='white').pack()
        entrada_gerente.pack()

        # boton para guardar
        tk.Button(
            form_d,                                  # donde
            text='Guardar',                          # texto
            bg = 'blue',                             # color de fondo
            fg = 'white',                            # color de las letras
            activebackground = 'red',               # color al presionar 
            relief= 'flat',                          # sin relieve
            command=guardar,                         # funcion
        ).pack(pady=5)


    # =======================
    #     BOTONES
    # =======================
    # marco de botones
    marco_botones = tk.Frame(contenedor_padre, bg='white')
    marco_botones.pack(side=tk.BOTTOM, fill=tk.X)

    # agregar

    tk.Button(
        marco_botones,                           # donde
        text='Agregar',                          # texto
        bg = 'green',                           # color de fondo
        fg = 'white',                            # color de las letras
        activebackground = 'blue',               # color al presionar 
        relief= 'flat',                          # sin relieve
        command=agregar,                         # funcion
        width=12                                 # tamaño (ancho)
    ).grid(row=0, column=1, padx=5) 

    frame_productos.pack(fill=tk.BOTH, expand=True)
