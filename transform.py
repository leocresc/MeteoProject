def transform(dati_meteo):
    container=dati_meteo['current']
    data_ora=container['time']
    temperatura=container['temperature_2m']
    umidita=container['relative_humidity_2m']
    vento=container['wind_speed_10m']
    if temperatura>28:
        livello_comfort="Caldo"
    elif temperatura <= 28 and temperatura >=15:
        livello_comfort="Gradevole"
    else:
        livello_comfort="Freddo"
    citta="Roma"
    data_ora=data_ora.replace("T"," ")
    clean_data={'data':data_ora,
                'temperatura':temperatura,
                'comfort':livello_comfort,
                'umidita':umidita,
                'vento':vento,
                'city':citta
                }
    return clean_data