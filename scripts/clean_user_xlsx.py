import pandas as pd

# Load Bairros de Mossoro sheet
df1_raw = pd.read_excel('bairros - mossoro - esgotamento.xlsx', sheet_name='Bairros de Mossoro')

# Row 3 is the header row
headers1 = df1_raw.iloc[3].tolist()
# Clean headers: remove trailing spaces, ensure unique names
# Columns 5 to 10 are details about Domicilios Particulares
# Column 5: Domicilios particulares (Total)
# Column 6: Ocupados
# Column 7: Uso ocasional
# Column 8: Vagos
# Column 9: % nao ocupados
# Column 10: Media moradores/domicilio
headers1 = [
    'codigo_bairro', 'bairro', 'area_km2', 'populacao_residente', 'densidade_hab_km2',
    'domicilios_particulares_total', 'domicilios_ocupados', 'domicilios_uso_ocasional', 
    'domicilios_vagos', 'pct_nao_ocupados', 'media_moradores_domicilio'
]

# Rows 4 to 30 contain the data (27 rows)
df1_data = df1_raw.iloc[4:31].copy()
df1_data.columns = headers1

# Convert types where appropriate
df1_data['codigo_bairro'] = df1_data['codigo_bairro'].astype(str)
df1_data['bairro'] = df1_data['bairro'].astype(str)
df1_data['area_km2'] = pd.to_numeric(df1_data['area_km2'])
df1_data['populacao_residente'] = pd.to_numeric(df1_data['populacao_residente'], errors='coerce').astype(int)
df1_data['densidade_hab_km2'] = pd.to_numeric(df1_data['densidade_hab_km2'])
df1_data['domicilios_particulares_total'] = pd.to_numeric(df1_data['domicilios_particulares_total']).astype(int)
df1_data['domicilios_ocupados'] = pd.to_numeric(df1_data['domicilios_ocupados']).astype(int)
df1_data['domicilios_uso_ocasional'] = pd.to_numeric(df1_data['domicilios_uso_ocasional']).astype(int)
df1_data['domicilios_vagos'] = pd.to_numeric(df1_data['domicilios_vagos']).astype(int)
df1_data['pct_nao_ocupados'] = pd.to_numeric(df1_data['pct_nao_ocupados'])
df1_data['media_moradores_domicilio'] = pd.to_numeric(df1_data['media_moradores_domicilio'])

# Save to data/bairros_mossoro.csv
df1_data.to_csv('data/bairros_mossoro.csv', index=False)
print("Saved data/bairros_mossoro.csv. Shape:", df1_data.shape)

# Load Esgotamento por bairro sheet
df2_raw = pd.read_excel('bairros - mossoro - esgotamento.xlsx', sheet_name='Esgotamento por bairro')

headers2 = [
    'codigo_bairro', 'bairro', 'rede_geral_ou_pluvial', 'fossa_septica_ligada_rede',
    'fossa_septica_nao_ligada_rede', 'fossa_rudimentar_ou_buraco', 'vala', 'rio_lago_corrego_mar',
    'outra_forma', 'sem_banheiro_sanitario', 'total_domicilios_esgotamento', 'pct_adequado'
]

# Rows 4 to 30 contain the data (27 rows)
df2_data = df2_raw.iloc[4:31].copy()
df2_data.columns = headers2

# Convert types where appropriate
df2_data['codigo_bairro'] = df2_data['codigo_bairro'].astype(str)
df2_data['bairro'] = df2_data['bairro'].astype(str)
for col in headers2[2:11]:
    df2_data[col] = pd.to_numeric(df2_data[col]).astype(int)
df2_data['pct_adequado'] = pd.to_numeric(df2_data['pct_adequado'])

# Save to data/esgotamento_por_bairro.csv
df2_data.to_csv('data/esgotamento_por_bairro.csv', index=False)
print("Saved data/esgotamento_por_bairro.csv. Shape:", df2_data.shape)
