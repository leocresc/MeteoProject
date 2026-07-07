# Pipeline ETL Dati Meteo (Roma)

Un progetto Data Engineering che esegue un processo ETL (Extract, Transform, Load) completo per raccogliere i dati meteorologici attuali di Roma e storicizzarli in un database.

## Tecnologie Utilizzate
* **Linguaggio:** Python
* **Librerie:** `requests`, `sqlite3`
* **Database:** SQLite
* **Fonte Dati:** API gratuita Open-Meteo

## Il Processo ETL
1. **Extract:** Chiamata HTTP all'API per recuperare i dati grezzi in formato JSON (temperatura, umidità e vento).
2. **Transform:**
   * Pulizia delle stringhe temporali (rimozione della "T" per standardizzazione SQL).
   * Arricchimento dei dati con l'aggiunta del campo `city`.
   * Logica condizionale per calcolare una nuova metrica: il `livello_comfort` (Caldo, Gradevole, Freddo) basato sui gradi registrati.
3. **Load:** Connessione al database SQLite locale, creazione della tabella strutturata (se non già esistente) e inserimento dei dati puliti pronti per l'analisi.

## Come eseguirlo
Assicurati di avere le librerie installate. Avviando lo script, il database `db.sql` verrà generato (o aggiornato) automaticamente con una nuova riga contenente l'ultima misurazione disponibile.