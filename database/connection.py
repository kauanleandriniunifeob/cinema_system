import sqlite3

def conectar():
    conn = sqlite3.connect("cinema.db")
    return conn