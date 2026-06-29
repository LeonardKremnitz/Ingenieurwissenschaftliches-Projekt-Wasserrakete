import os
import glob
import numpy as np
import pandas as pd

#Konstanten definieren
D_Flasche = 80e-3 # 80 mm Durchmesser
A_Flasche = np.pi / 4 * D_Flasche**2
rho_Luft = 1.2
 
def calc_cw(f, u):
    return 2 * np.abs(f) / (rho_Luft * u**2 * A_Flasche)

# Hauptordner definieren
base_path = "C:/Studium/2. Semester/Ingenieurwissenschaftliches Projekt/20250529-IngenP-Wasserrakete/20250529-IngenP-Wasserrakete/0-Messungen"

ergebnisse = []

# Schleife über Unterordner
# Sucht nach allen .csv-Dateien in der Ordnerstruktur
csv_dateien = glob.glob(os.path.join(base_path, "**/*.csv"), recursive=True)


for datei_pfad in csv_dateien:
    try:

        # Teilt den Pfad in Ordnernamen 
        path_parts = datei_pfad.replace("\\", "/").split("/")
        
     
        spitze = "Unbekannt"
        
        for part in path_parts:
            if "Spitze" in part:
                spitze = part
            
            if "ms" in part:
                try:
                    geschwindigkeit = int(part.replace("ms", ""))
                except:
                    pass

        #CSV-Datei einlesen
        df = pd.read_csv(datei_pfad, skiprows=7, sep=";", decimal=",") #df = cvs datei werte
        df.columns = ["t", "fx", "fy", "fz", "Mx", "My", "Mz"]
        print(df.head())

        #Berechnungen durchführen
        mean_fy = np.mean(df["fy"])
        cw_wert = calc_cw(mean_fy, geschwindigkeit)
        
        reynolds = (geschwindigkeit * D_Flasche) / 15e-6
        std_abweichung = df["fy"].std()
        varianz = df["fy"].var()
        #Ergebnisse in Liste
        ergebnisse.append({
            "Datei-Pfad": os.path.basename(datei_pfad),
            "Spitzengeometrie": spitze,
            "Geschwindigkeit [m/s]": geschwindigkeit,
            "Datenpunkte": len(df),
            "Mittelwert Fy [N]": round(mean_fy, 5),
            "cw-Wert": round(cw_wert, 4),
            "Reynolds-Zahl": int(reynolds),
            "Standardabweichung":round(std_abweichung, 5),
            "Varianz":round(varianz, 5)
        })
        
    except Exception as e:
        print(f"Fehler beim Verarbeiten von {datei_pfad}: {e}")



print(f"Die Standardabweichung beträgt: {std_abweichung}")
#Ergebnisse inDataFrame konvertieren
df_final = pd.DataFrame(ergebnisse)

#Export Excel-Datei
excel_output_path = os.path.join(base_path, "Cw_Auswertung_Standardabweichungxz.xlsx")
df_final.to_excel(excel_output_path, index=False, sheet_name="Messdaten_Zusammenfassung")

print(excel_output_path)
print(f"Die Standardabweichung beträgt: {std_abweichung}")