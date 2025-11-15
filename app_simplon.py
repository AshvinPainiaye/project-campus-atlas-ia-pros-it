import csv
import urllib.request

data_url = "https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv"

response = urllib.request.urlopen(data_url)
lines = [line.decode('utf-8') for line in response.readlines()]

data = csv.DictReader(lines)

ventes = {}
for row in data:
    produit = row['produit']
    qte = int(row['qte'])
    if produit in ventes:
        ventes[produit] += qte
    else:
        ventes[produit] = qte

produit_max = max(ventes, key=ventes.get)
produit_min = min(ventes, key=ventes.get)

print(f"Produit le plus vendu : {produit_max} ({ventes[produit_max]} qte)")
print(f"Produit le moins vendu : {produit_min} ({ventes[produit_min]} qte)")


# QUESTION 7A
import pandas as pd
import plotly.express as px

data = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

figure = px.pie(data, values='qte', names='produit', title='quantité vendue par produit')
figure.write_html('ventes-par-produit.html')
print('ventes-par-produit.html généré avec succès !')

# QUESTION 7B
data["ca"] = data["qte"] * data["prix"]

figure = px.pie(data, values='ca', names='produit', title="chiffre d'affaire par produit")
figure.write_html('ca-par-produit.html')
print('ca-par-produit.html généré avec succès !')
