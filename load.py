import sqlite3
def load(clean_data):
    connessione=sqlite3.connect('db.sql')
    cursore = connessione.cursor()
    cursore.execute("""CREATE TABLE IF NOT EXISTS Meteo(
        id INTEGER primary key AUTOINCREMENT,
        data varchar(50),
        temperatura varchar(50),
        comfort varchar(50),
        umidita varchar(50),
        vento varchar(50),
        city varchar(50)
    );"""
    )
    cursore.execute("INSERT INTO Meteo(data,temperatura,comfort,umidita,vento,city) values(?,?,?,?,?,?)",(clean_data['data'],clean_data['temperatura'],clean_data['comfort'],clean_data['umidita'],clean_data['vento'],clean_data['city']))
    connessione.commit()
    connessione.close()