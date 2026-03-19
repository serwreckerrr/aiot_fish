import mysql.connector

def get_db():
    return mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="rubi12345678",
        database="aiot_fish"
    )