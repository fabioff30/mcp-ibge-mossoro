import urllib.request
import json
import os

endpoints = {
    "1.1_faixa_etaria": "https://servicodados.ibge.gov.br/api/v3/agregados/9514/periodos/2022/variaveis/93?localidades=N6[2408003]&classificacao=2[6794]|287[93070,93084,93085,93086,93087,93088,93089,93090,93091,93092,93093,93094,93095,93096,93097,93098,49108,49109,60040,60041,6653]",
    "1.2_pop_total": "https://servicodados.ibge.gov.br/api/v3/agregados/9514/periodos/2022/variaveis/93?localidades=N6[2408003]",
    "1.3_serie_historica": "https://servicodados.ibge.gov.br/api/v3/agregados/6579/periodos/-6/variaveis/9324?localidades=N6[2408003]",
    "2.1_pib_mossoro": "https://servicodados.ibge.gov.br/api/v3/agregados/5938/periodos/2022/variaveis/37?localidades=N6[2408003]",
    "2.2_pib_comparativo": "https://servicodados.ibge.gov.br/api/v3/agregados/5938/periodos/2022/variaveis/37?localidades=N6[2408003,2408102,2401453,2402303]",
    "2.3_renda_mensal": "https://servicodados.ibge.gov.br/api/v3/agregados/10280/periodos/2022/variaveis/13536|13537?localidades=N6[2408003]&classificacao=2[6794]|11913[96165]",
    "3.1_domicilios": "https://servicodados.ibge.gov.br/api/v3/agregados/4712/periodos/2022/variaveis/381?localidades=N6[2408003]",
    "3.2_densidade_area": "https://servicodados.ibge.gov.br/api/v3/agregados/4714/periodos/2022/variaveis/614|6318?localidades=N6[2408003]",
    "3.3_esgotamento": "https://servicodados.ibge.gov.br/api/v3/agregados/6805/periodos/2022/variaveis/381?localidades=N6[2408003]&classificacao=11558[all]"
}

os.makedirs("test_responses", exist_ok=True)

headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}

for key, url in endpoints.items():
    print(f"Testing {key}...")
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as response:
            data = response.read().decode('utf-8')
            parsed = json.loads(data)
            out_file = f"test_responses/{key}.json"
            with open(out_file, "w", encoding="utf-8") as f:
                json.dump(parsed, f, indent=2, ensure_ascii=False)
            print(f"  Success! Saved to {out_file}")
            print(f"  Keys returned: {[x.get('id') for x in parsed] if isinstance(parsed, list) else parsed.keys()}")
    except Exception as e:
        print(f"  Failed {key}: {e}")
