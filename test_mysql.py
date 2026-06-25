import mysql.connector

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Manish@2003",
    database="facerecognition"
)

print("Connected Successfully")