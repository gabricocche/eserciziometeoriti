"""
Attività Meteoriti 17/12/2025
"""

import httpx, pandas as pd, folium, numpy as np, matplotlib.pyplot as plt, webbrowser, os

url_dataset = "https://gabrielecocchetti.it/hosting/tpi/meteoriti17122025.json"
try:    
    response = httpx.get(url_dataset)
    response.raise_for_status()
    dati_meteoriti = response.json()
    print("Dati scaricati con successo!")
    print(f"Numero di meteoriti: {len(dati_meteoriti)}")
except httpx.HTTPStatusError as exc:
    print(f"Errore HTTP: {exc}")
except httpx.RequestError as exc:
    print(f"Errore di richiesta: {exc}")

print(dati_meteoriti[0])
print(dati_meteoriti[0].keys())

# Conversioni delle masse e degli anni
masse_float = []
anni_int = []

for item in dati_meteoriti:
    mass_str = item.get('mass')
    year_data = item.get('year')

    if mass_str is not None:
        try:
            masse_float.append(float(mass_str))
        except ValueError:
            pass

    if year_data is not None:
        try:
            anni_int.append(int(float(year_data)))
        except (ValueError, TypeError):
            pass

# Distribuzione delle masse

plt.figure(figsize=(10, 6))
plt.hist(masse_float, bins=50, edgecolor='black', log=True)
plt.xlabel("Massa (g)")
plt.ylabel("Frequenza (Scala Logaritmica)")
plt.title("Distribuzione delle Masse dei Meteoriti")
plt.grid(axis='y', alpha=0.75)
plt.show()

# Mappa dei meteoriti

# Creazione del DataFrame
df_meteoriti = pd.DataFrame(dati_meteoriti)
df_meteoriti['latitudine'] = pd.to_numeric(df_meteoriti['lat'], errors='coerce')
df_meteoriti['longitudine'] = pd.to_numeric(df_meteoriti['long'], errors='coerce')
df_meteoriti = df_meteoriti.dropna(subset=['latitudine', 'longitudine'])

media_lat = df_meteoriti['latitudine'].mean()
media_lon = df_meteoriti['longitudine'].mean()

mappa_meteoriti = folium.Map(location=[media_lat, media_lon], zoom_start=2)

for index, row in df_meteoriti.iterrows():
    lat = row['latitudine']
    lon = row['longitudine']
    nome = row['name']
    folium.Marker([lat, lon], popup=nome).add_to(mappa_meteoriti)

# Visualizzo la mappa
mappa_meteoriti.save("mappa_meteoriti.html")
file_path = os.path.abspath("mappa_meteoriti.html")
webbrowser.open(f"file://{file_path}")