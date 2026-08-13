import sqlite3 as sql


DB_PATH = "C:\\Users\\lapinto\\Documents\\ITU_Python\\SQLite_con_python\\sqlite_pyhton_api\\database\\prueba.db"


def createDB():
   conn =  sql.connect(DB_PATH)
   cursor = conn.cursor()
   cursor.execute(
      """CREATE TABLE IF NOT EXISTS prueba(
        caratula text,
        numero integer,
        indice integer
      )"""
   )
   conn.commit()
   conn.close()
    

def addValues():
   conn =  sql.connect(DB_PATH)
   cursor = conn.cursor()
   data = [
      ('pepe/ariel', 122, 4),
      ('Angel', 123, 5), 
      ('aaaa', 124, 6), 
      ('ffff', 125, 7), 
      ('dddd', 126, 8)
    ]
   cursor.executemany("""INSERT INTO prueba VALUES(?, ?, ?)""", data)
   conn.commit()
   conn.close() 

if __name__=="__main__":
    createDB()
    addValues()