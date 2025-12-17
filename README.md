# PROGETTO METEORITI

Questo progetto Python analizza e visualizza dati relativi ai meteoriti, scaricati da un dataset da me pubblicato, basato su report NASA. Il file principale è `attivitàmeteoriti - v.2.py`.

## Funzionalità
- Scarica dati JSON sui meteoriti da una fonte online
- Estrae e converte masse e anni dei meteoriti
- Visualizza la distribuzione delle masse tramite istogramma (matplotlib)
- Crea una mappa interattiva dei luoghi di caduta dei meteoriti (folium)
- Apre automaticamente la mappa nel browser

## Dipendenze
- Python 3.8+
- httpx
- pandas
- folium
- numpy
- matplotlib

## Installazione
Installa le dipendenze con:

```bash
pip install httpx pandas folium numpy matplotlib
```

## Utilizzo
Esegui lo script Python:

```bash
python "attivitàmeteoriti - v.2.py"
```

## Output
- Un istogramma delle masse dei meteoriti
- Un file `mappa_meteoriti.html` che mostra la posizione dei meteoriti su una mappa interattiva, aperta automaticamente nel browser

## Fonte dati
I dati sono scaricati da:
https://gabrielecocchetti.it/hosting/tpi/meteoriti17122025.json

## Note
- Il file HTML della mappa viene creato nella stessa cartella dello script.
