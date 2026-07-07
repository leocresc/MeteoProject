from extract import extract
from transform import transform
from load import load
import sys
try:
    dati_estratti=extract()
except Exception as e:
    print("Estrazione dati fallita")
    sys.exit()
try:
    dati_trasformati=transform(dati_estratti)
except Exception as e:
    print("Trasformazione dati fallita")
    sys.exit()
try:
    load(dati_trasformati)
except Exception as e:
    print("Caricamento dati nel db fallito")
