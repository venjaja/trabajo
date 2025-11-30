import mysql.connector
# pip install mysql-conector-python

def conectar():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='inventario'
    )

