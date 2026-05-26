# Mossoró IBGE MCP Server 🚀

O **Mossoró IBGE MCP Server** é um servidor implementado seguindo o padrão **Model Context Protocol (MCP)** da Anthropic. Ele disponibiliza a modelos de Inteligência Artificial (como Claude 3.5 Sonnet, GPT-4o, Gemini, etc.) acesso estruturado e direto a dados oficiais do **Censo Demográfico 2022** e do **PIB** para a cidade de **Mossoró (RN)**.

O servidor combina consultas dinâmicas às APIs públicas agregadas do IBGE/SIDRA com dados extremamente granulares a nível de bairros fornecidos por planilhas locais preprocessadas, tornando-se uma ferramenta indispensável para análises econômicas, demográficas e habitacionais da capital do Semiárido potiguar.

---

## 🌟 Funcionalidades

- 📈 **PIB e Economia**: Acesso ao PIB municipal e comparativos diretos com municípios vizinhos (Baraúna, Caraúbas) e a capital Natal.
- 👥 **Demografia de Ponta**: Faixa etária detalhada (pirâmide etária), evolução populacional e estimativas de anos anteriores.
- 💵 **Renda do Trabalhador**: Rendimento nominal médio e mediano mensal das pessoas com rendimento.
- 🏠 **Habitação e Domicílios**: Densidade demográfica, área territorial, número total de domicílios e taxas de ocupação.
- 🚰 **Saneamento Geral**: Penetração do esgotamento sanitário adequado no município.
- 🏘️ **Dados Granulares por Bairro (27 bairros)**:
  - Listagem populacional ordenada.
  - Perfil de domicílios ocupados, de uso ocasional e vagos.
  - Detalhamento completo dos sistemas de esgotamento de cada bairro (rede pluvial, fossa séptica ligada ou não à rede, fossa rudimentar, sem sanitário).
  - Ferramenta de comparação estatística lado a lado entre múltiplos bairros.

---

## 🛠️ Requisitos

- [Node.js](https://nodejs.org/) (Versão recomendada: >= 18)
- NPM (incluso com o Node)

---

## ⚙️ Instalação e Configuração

### 1. Clonar e Instalar o Servidor
Clone este repositório no seu computador e instale as dependências:

```bash
cd "/Users/fabiofariasfigueiroa/Desktop/MCP IBGE Mossoró"
npm install
npm run build
```

### 2. Adicionar ao Claude Desktop
Abra o arquivo de configuração do seu Claude Desktop (`claude_desktop_config.json`). No macOS, ele fica em:
`~/Library/Application Support/Claude/claude_desktop_config.json`

Adicione a seguinte configuração no objeto `"mcpServers"`:

```json
{
  "mcpServers": {
    "mcp-ibge-mossoro": {
      "command": "node",
      "args": [
        "/Users/fabiofariasfigueiroa/Desktop/MCP IBGE Mossoró/build/index.js"
      ]
    }
  }
}
```

### 3. Adicionar ao Cursor IDE
1. Abra o Cursor e vá nas configurações (`Settings` -> `Features` -> `MCP`).
2. Clique em **+ Add New MCP Server**.
3. Configure os seguintes valores:
   - **Name**: `mcp-ibge-mossoro`
   - **Type**: `stdio`
   - **Command**: `node "/Users/fabiofariasfigueiroa/Desktop/MCP IBGE Mossoró/build/index.js"`
4. Clique em **Save**.

---

## 🛠️ Ferramentas Disponíveis (MCP Tools)

| Nome da Ferramenta | Descrição | Parâmetros |
| --- | --- | --- |
| `get_total_population` | Retorna a população total residente de Mossoró (Censo 2022). | Nenhuns |
| `get_population_by_age_group` | Retorna a pirâmide etária com dados de proporção (%) por faixa etária. | Nenhuns |
| `get_population_history` | Tabela com a série histórica das estimativas populacionais do município. | Nenhuns |
| `get_gdp_pib` | PIB a preços correntes de Mossoró em Reais (2022). | Nenhuns |
| `compare_gdp_neighbors` | Tabela comparativa e cálculo de proporção do PIB de Mossoró vs. vizinhos. | Nenhuns |
| `get_average_income` | Renda nominal média e mediana mensal dos trabalhadores (Censo 2022). | Nenhuns |
| `get_households_count` | Total de domicílios permanentes ocupados mapeados no Censo 2022. | Nenhuns |
| `get_density_area` | Área territorial total (km²) e densidade demográfica (hab/km²). | Nenhuns |
| `get_city_sanitation` | Detalhamento geral da penetração de esgoto adequado no município. | Nenhuns |
| `list_neighborhoods` | Lista todos os 27 bairros com população, área, densidade e moradores/dom. | Nenhuns |
| `get_neighborhood_demographics` | Estatísticas demográficas e de ocupação de um bairro específico. | `query` (nome ou código) |
| `get_neighborhood_sanitation` | Detalhamento dos tipos de saneamento e % de adequação por bairro. | `query` (nome ou código) |
| `compare_neighborhoods` | Cria tabelas lado a lado comparando múltiplos bairros selecionados. | `bairros` (array de strings) |

---

## 📈 Exemplos de Perguntas para Fazer à IA

Depois de configurar o servidor MCP, você pode conversar com o assistente e fazer perguntas como:

- *"Qual o PIB de Mossoró comparado ao de Natal, Baraúna e Caraúbas?"*
- *"Como é dividida a pirâmide etária de Mossoró?"*
- *"Quais são os 3 bairros mais populosos de Mossoró? Me diga também a densidade de cada um deles."*
- *"Compare as condições de saneamento (esgotamento adequado) entre o bairro Abolição e o Alto do Sumaré."*
- *"Quais bairros de Mossoró possuem a maior taxa de domicílios vagos?"*
- *"Qual a média de moradores por domicílio no bairro Centro?"*

---

## 🏗️ Desenvolvimento e Estrutura de Pastas

```
├── data/
│   ├── bairros_mossoro.csv            # Dados demográficos locais por bairro
│   └── esgotamento_por_bairro.csv     # Dados de esgoto locais por bairro
├── src/
│   └── index.ts                       # Implementação principal do servidor MCP (TypeScript)
├── build/
│   └── index.js                       # Servidor compilado (JavaScript executável)
├── package.json                       # Dependências e scripts do projeto
├── tsconfig.json                      # Configuração do compilador TypeScript
└── README.md                          # Documentação de referência
```

Para rodar em modo de desenvolvimento com hot-reload (usando ts-node):
```bash
npm run dev
```

---

## 📝 Licença

Este projeto está licenciado sob a licença MIT. Desenvolvido para facilitar o acesso à informação pública e fomentar a cultura de Letramento de Dados.
