import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv("../data/qualite_air.csv")
pm25 = np.array(data["PM25"])
temperature = data["Temperature"].to_numpy()

moyenne = np.mean(pm25)
minimum = np.min(pm25)
maximum = np.max(pm25)
ecart_type = np.std(pm25)
correlation = np.corrcoef(temperature, pm25)[0, 1]
a, b = np.polyfit(temperature, pm25, 1)
prediction = a * 25 + b

with open("../results/resultats.txt", "w", encoding="utf-8") as f:
    f.write("=== RESULTATS DE L'ANALYSE DE LA QUALITE DE L'AIR ===\n")
    f.write(f"Nombre d'observations : {data.shape[0]}\n")
    f.write(f"Nombre de colonnes : {data.shape[1]}\n")
    f.write(f"Temperature maximale : {data['Temperature'].max()} °C\n")
    f.write(f"PM2.5 maximale : {maximum} ug/m3\n")
    f.write(f"PM2.5 minimale : {minimum} ug/m3\n")
    f.write(f"PM2.5 moyenne : {moyenne:.2f} ug/m3\n")
    f.write(f"Ecart-type PM2.5 : {ecart_type:.2f} ug/m3\n")
    f.write(f"Coefficient de correlation : {correlation:.4f}\n")
    f.write(f"Modele : PM2.5 = {a:.4f} * Temperature + {b:.4f}\n")
    f.write(f"Estimation PM2.5 pour 25 °C : {prediction:.2f} ug/m3\n")

plt.figure(figsize=(8, 5))
sns.histplot(data=data, x="PM25", bins=6)
plt.title("Distribution des concentrations PM2.5")
plt.savefig("../results/histogramme_pm25.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.boxplot(data=data, x="Station", y="PM25")
plt.title("Comparaison des PM2.5 par station")
plt.savefig("../results/boxplot_pm25.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.scatterplot(data=data, x="Temperature", y="PM25", hue="Station")
plt.title("Temperature et concentration PM2.5")
plt.savefig("../results/scatterplot_temp_pm25.png")
plt.close()

plt.figure(figsize=(8, 5))
sns.regplot(x=temperature, y=pm25, ci=None)
plt.title("Regression lineaire : Temperature et PM2.5")
plt.savefig("../results/regression_temp_pm25.png")
plt.close()

print("Analyse terminee avec succes !")
