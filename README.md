# SWITAB: Dashboard Interativo de Permanência e Participação Feminina na Computação

Painel analítico e interativo desenvolvido para a disciplina de **Técnicas Avançadas em Linguagens de Programação / Visualização de Dados (TALP 2026.2)**.

Aplicação interativa em **Plotly Dash** para análise exploratória e visualização de dados do projeto **SWITAB**, estruturada segundo o modelo aninhado de *Visualization Analysis and Design* (Tamara Munzner).


## 📌 Sobre o Projeto

**WITAB** significa **Supporting Women in Technology Across Borders** ("Apoiando Mulheres na Tecnologia Através das Fronteiras"). Neste painel, **SWITAB** identifica essa iniciativa interinstitucional, voltada a mitigar a sub-representação e a evasão de mulheres nos cursos de tecnologia e computação em Pernambuco.

Este projeto consolida um **painel analítico interativo em Dash/Plotly** para explorar indicadores descritivos da iniciativa:
- Comparação de status e taxas de inatividade entre grupos;
- Leitura da distribuição de papéis de participação por instituição e curso;
- Exploração do contexto profissional e étnico-racial das participantes.

A fundamentação teórica e as escolhas de interface baseiam-se no modelo de visualização aninhado de **Tamara Munzner** e no catálogo de **Dashboard Design Patterns** (Bach et al., 2022).

## 👥 Autores

- **Bruno Morato**
- **Lhaíslla Cavalcanti**

## 🚀 Como Executar o Projeto Localmente

### Pré-requisitos
- **Python 3.10** ou superior instalado
- **Git** instalado

### Passo a Passo

1. **Clonar o repositório:**
   ```bash
   git clone https://github.com/lhaislla/TALP
   cd TALP
   ```

2. **Criar e ativar o ambiente virtual (`venv`):**
   - **No Windows:**
     ```bash
     python -m venv venv
     .\venv\Scripts\activate
     ```
   - **No Linux / macOS:**
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```
   *(Quando ativado, o prefixo `(venv)` aparecerá na linha do seu terminal).*

3. **Instalar as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Executar a aplicação:**
   ```bash
   python app.py
   ```

5. **Acessar o painel no navegador:**
   Abra o endereço: [http://127.0.0.1:8050/](http://127.0.0.1:8050/)

## 📊 Estrutura e Recursos de Interatividade

O dashboard adota o gênero analítico (*Analytic Dashboard*) com layout estratificado e organização por abas temáticas para evitar sobrecarga de informação (*visual clutter*):

### 1. Filtros Globais e Parametrização
O painel dispõe de controles dinâmicos de filtragem múltipla com suporte a seleção individual, seleção total em lote (**"Select All"**) e botão dedicado de reset:

- **INSTITUIÇÃO (IES):** Seleção múltipla com suporte a *Select All*. Domínio:
  - `CESAR SCHOOL`
  - `UFPE`
  - `UFRPE`
  - `UNICAP`
  - `UPE`
- **CURSO:** Seleção múltipla com suporte a *Select All*. Domínio:
  - `Análise e Desenvolvimento de Sistemas`
  - `Banco de Dados (Ciência de Dados e IA)`
  - `Ciência da Computação`
  - `Engenharia da Computação`
  - `Inteligência Artificial`
  - `Lic Química`
  - `Licenciatura em Computação`
  - `Sistemas de Informação`
  - `Sistemas para Internet`
- **PAPEL NO PROJETO:** Seleção múltipla com suporte a *Select All*. Domínio:
  - `Embaixadora`
  - `Mentora`
  - `Mentorada`
  - `não iniciou no projeto`
- **STATUS:** Seleção múltipla com suporte a *Select All*. Domínio:
  - `ATIVA`
  - `INATIVA`
  - `NÃO INFORMADO`
- **TURNO:** Seleção múltipla com suporte a *Select All*. Domínio:
  - `Matutino`
  - `Noturno`
  - `Verspertino`
- **Botão "Limpar filtros":** Ação imediata que redefine todas as caixas de seleção para o estado inicial, restaurando a visão global e irrestrita da base de dados.

### 2. Navegação por Abas Temáticas

#### Aba 1: Permanência
- **Pertencimento e pensamento em desistir:** barras horizontais empilhadas a 100%, com proporções condicionais por nível de pertencimento.
- **Pensamento em desistir por experiência prévia:** barras horizontais empilhadas a 100%.

#### Aba 2: Status das participantes
- **Taxa de inatividade:** gráfico de pontos que compara a proporção de registros INATIVOS entre os registros ATIVOS ou INATIVOS de cada grupo.
- **Proporção de status:** barras horizontais empilhadas a 100%, usando o mesmo agrupamento selecionado. O agrupamento pode ser por turno, curso, instituição, papel ou tipo de instituição.

#### Aba 3: Participação acadêmica
- **Número de participantes por papel e IES:** contagens para comparar volumes entre instituições.
- **Composição dos papéis por curso:** barras horizontais empilhadas a 100%, para comparar proporções dentro de cada curso.

#### Aba 4: Perfil socioeconômico
- **Situação profissional por faixa de renda:** colunas verticais agrupadas com contagens por categoria profissional.
- **Participantes por raça/cor e IES:** barras horizontais empilhadas com contagens por instituição.

Os gráficos percentuais usam escalas de 0% a 100%, e os hovers mostram contagens e denominadores válidos. Os gráficos socioeconômicos mostram contagens e identificam explicitamente a unidade como número de participantes. Categorias sem resposta são apresentadas como não informadas quando disponíveis.

### 3. Detalhe sob Demanda (*Tooltips & Hover*)
- Inspeção ao passar o cursor sobre as barras e pontos, exibindo categorias, contagens, proporções e denominadores sem sobrecarregar a interface.

### 4. Origem do indicador de risco

O painel usa a categoria do campo `risco_evasao` quando esse campo existe e contém dados. Se estiver ausente ou inteiramente vazio, a aplicação calcula uma categoria exploratória: alto quando pensamento em desistir é 4 ou 5 e pertencimento é 1 ou 2; médio quando a condição de alto não se aplica e pensamento em desistir é 3 ou mais ou pertencimento é 1 ou 2; baixo nos demais casos. A disponibilidade do campo não significa que a classificação tenha sido produzida por essa regra.

## 🛠️ Tecnologias Utilizadas

- **Linguagem:** Python 3.14.6 (ambiente virtual `.venv`)
- **Framework Web & Interface:** Dash (`dash`, `dash-core-components`, `dash-html-components`, `dash-bootstrap-components`)
- **Visualização de Dados:** Plotly Express & Plotly Graph Objects
- **Manipulação de Dados:** Pandas & NumPy
- **Dados Geográficos:** GeoPandas / GeoJSON (Malha municipal de PE - IBGE)

## 📁 Estrutura de Diretórios

```text
TALP/
├── app.py                  # Aplicação principal (layout Dash, callbacks e servidor)
├── SWITAB.csv              # Base de dados anonimizada das participantes
├── requirements.txt        # Lista de dependências e bibliotecas do projeto
├── README.md               # Documentação técnica e instruções de execução
├── assets/                 # Folhas de estilo customizadas (CSS) e imagens
└── data/                   # Arquivos auxiliares e malhas geoespaciais (GeoJSON)
```