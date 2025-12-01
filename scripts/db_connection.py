import mysql.connector

def get_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="PMpranav@1228",
        database="olympic_2020",
        allow_local_infile=True
    )
    return conn