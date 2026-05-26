import urllib.request
import zipfile
import io
import pandas as pd

print("Extracting domicilio data (correct filter)...")
url_domicilio = "https://ftp.ibge.gov.br/Censos/Censo_Demografico_2022/Agregados_por_Setores_Censitarios/Agregados_por_Bairro_xlsx/Agregados_por_bairros_caracteristicas_domicilio2_BR_20250417.zip"
headers = {'User-Agent': 'Mozilla/5.0'}

req = urllib.request.Request(url_domicilio, headers=headers)
with urllib.request.urlopen(req) as response:
    z = zipfile.ZipFile(io.BytesIO(response.read()))
    xlsx_data = z.read('Agregados_por_bairros_caracteristicas_domicilio2_BR.xlsx')
    
df_domicilio = pd.read_excel(io.BytesIO(xlsx_data))
print("Finished reading Excel. Total rows in Brazil:", len(df_domicilio))

# Filter rows where CD_BAIRRO starts with 2408003
df_domicilio['CD_BAIRRO_str'] = df_domicilio['CD_BAIRRO'].astype(str)
df_mossoro_domicilio = df_domicilio[df_domicilio['CD_BAIRRO_str'].str.startswith('2408003')]

# Drop the temporary column
df_mossoro_domicilio = df_mossoro_domicilio.drop(columns=['CD_BAIRRO_str'])

print(f"Found {len(df_mossoro_domicilio)} Mossoró rows.")
if len(df_mossoro_domicilio) > 0:
    df_mossoro_domicilio.to_csv("data/bairros_domicilio_mossoro.csv", index=False)
    print("Saved to data/bairros_domicilio_mossoro.csv")
else:
    print("WARNING: Still could not find any rows starting with 2408003!")
