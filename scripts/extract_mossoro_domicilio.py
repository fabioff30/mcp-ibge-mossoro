import urllib.request
import zipfile
import io
import pandas as pd
import os

print("Extracting domicilio data...")
url_domicilio = "https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_xlsx/Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip"
headers = {'User-Agent': 'Mozilla/5.0'}

req = urllib.request.Request(url_domicilio, headers=headers)
with urllib.request.urlopen(req) as response:
    z = zipfile.ZipFile(io.BytesIO(response.read()))
    xlsx_data = z.read('Agregados_por_bairros_caracteristicas_domicilio2_BR.xlsx')
    
df_domicilio = pd.read_excel(io.BytesIO(xlsx_data))
print("Columns in domicilio:")
print(list(df_domicilio.columns)[:15])

# Find Mossoró code 2408003 in any column
for col in df_domicilio.columns:
    unique_vals = df_domicilio[col].astype(str).unique()
    if '2408003' in unique_vals:
        print(f"Found Mossoró code 2408003 in column '{col}'!")
        df_mossoro_domicilio = df_domicilio[df_domicilio[col].astype(str) == '2408003']
        df_mossoro_domicilio.to_csv("data/bairros_domicilio_mossoro.csv", index=False)
        print(f"Saved {len(df_mossoro_domicilio)} rows to data/bairros_domicilio_mossoro.csv")
        break
else:
    print("Could not find 2408003 in any column.")
