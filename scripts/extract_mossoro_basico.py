import urllib.request
import zipfile
import io
import pandas as pd
import os

print("Extracting basico data...")
url_basico = "https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_xlsx/Agregados_por_bairros_basico_BR_20260520.zip"
headers = {'User-Agent': 'Mozilla/5.0'}

req = urllib.request.Request(url_basico, headers=headers)
with urllib.request.urlopen(req) as response:
    z = zipfile.ZipFile(io.BytesIO(response.read()))
    xlsx_data = z.read('Agregados_por_bairros_basico_BR.xlsx')
    
df_basico = pd.read_excel(io.BytesIO(xlsx_data))
print("Columns in basico:")
print(list(df_basico.columns)[:15])

# Mossoró has CD_MUN = '2408003' or similar. Let's check how CD_MUN is represented.
# Let's inspect the unique CD_MUN values or filter for Mossoró.
# We will check if 'CD_MUN' or 'CD_MUNICIPIO' exists.
# Let's find columns with 'CD_' or 'MUN'
mun_cols = [c for c in df_basico.columns if 'MUN' in str(c).upper() or 'CD' in str(c).upper()]
print("Municipality/Code columns found:", mun_cols)

# Filter for Mossoró (municipality code 2408003). Since it might be stored as integer or string:
# Let's search for 2408003 or '2408003'
for col in df_basico.columns:
    unique_vals = df_basico[col].astype(str).unique()
    if '2408003' in unique_vals:
        print(f"Found Mossoró code 2408003 in column '{col}'!")
        df_mossoro_basico = df_basico[df_basico[col].astype(str) == '2408003']
        df_mossoro_basico.to_csv("data/bairros_basico_mossoro.csv", index=False)
        print(f"Saved {len(df_mossoro_basico)} rows to data/bairros_basico_mossoro.csv")
        break
else:
    print("Could not find 2408003 in any column.")
