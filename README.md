# Análise de Dados Ambientais para Soluções Sustentáveis nas Cidades

Projeto desenvolvido para a disciplina **Data Science Fundamentals** focando na análise de dados ambientais urbanos para propor soluções sustentáveis.

## 📋 Descrição

Este projeto realiza uma análise completa de dados ambientais de cidades brasileiras, incluindo:
- Consumo energético
- Qualidade do ar (AQI)
- Produção de resíduos sólidos
- Uso de recursos hídricos
- Áreas verdes
- Indicadores socioeconômicos

## 🗂️ Estrutura do Projeto

```
data-science-fundamentals/
│
├── dados_ambientais.csv              # Dataset original
├── analise_dados_ambientais.py       # Código-fonte principal da análise
├── RELATORIO.md                      # Relatório completo em Markdown
├── gerar_pdf.py                      # Script para gerar PDF do relatório
├── requirements.txt                  # Dependências do projeto
├── ROTEIRO_APRESENTACAO.md           # Roteiro detalhado para o vídeo pitch
├── GUIA_RAPIDO_APRESENTACAO.md       # Guia rápido para consulta durante gravação
├── README.md                         # Este arquivo
│
├── graficos/                         # Diretório com gráficos gerados
│   ├── 01_evolucao_consumo_energia.png
│   ├── 02_qualidade_ar_cidades.png
│   ├── 03_residuos_vs_populacao.png
│   ├── 04_matriz_correlacao.png
│   ├── 05_indicadores_sustentabilidade.png
│   └── 06_evolucao_temporal.png
│
└── (arquivos gerados após execução)
    ├── dados_ambientais_processados.csv
    ├── relatorio_estatisticas.txt
    └── RELATORIO.pdf (após conversão)
```

## 🚀 Como Executar

### 1. Instalação das Dependências

```bash
pip install -r requirements.txt
```

### 2. Executar a Análise

```bash
python analise_dados_ambientais.py
```

O script irá:
- Carregar e limpar os dados
- Realizar análise exploratória
- Identificar padrões e anomalias
- Gerar 6 gráficos de visualização
- Exportar resultados e estatísticas


## 📊 Resultados

### Gráficos Gerados

1. **Evolução do Consumo Energético**: Tendência temporal do consumo por cidade
2. **Qualidade do Ar por Cidade**: Comparação do AQI médio entre cidades
3. **Resíduos vs População**: Relação entre população e produção de resíduos
4. **Matriz de Correlação**: Correlações entre variáveis ambientais
5. **Indicadores de Sustentabilidade**: Comparação de múltiplos indicadores
6. **Evolução Temporal**: Tendências de múltiplos indicadores ao longo do tempo

### Arquivos de Saída

- `dados_ambientais_processados.csv`: Dataset limpo e transformado
- `relatorio_estatisticas.txt`: Estatísticas descritivas e correlações
- `graficos/*.png`: Todos os gráficos gerados em alta resolução

## 🔍 Principais Funcionalidades do Código

### Limpeza de Dados
- Verificação e remoção de valores nulos
- Identificação e remoção de duplicatas
- Validação de consistência
- Detecção de outliers usando IQR

### Análise Exploratória
- Estatísticas descritivas
- Análise de correlações
- Criação de variáveis derivadas
- Classificação de qualidade do ar

### Visualizações
- Gráficos de linha para evolução temporal
- Gráficos de barras para comparações
- Gráficos de dispersão para relações
- Heatmaps para correlações
- Visualizações múltiplas (subplots)

### Insights e Recomendações
- Cálculo de índices de sustentabilidade
- Identificação de cidades mais sustentáveis
- Análise de eficiência energética
- Recomendações práticas

## 📈 Principais Descobertas

1. **Crescimento anual** de 3-5% no consumo energético
2. **Correlação forte** entre população e indicadores ambientais
3. **Importância das áreas verdes** para qualidade do ar
4. **Top 5 cidades mais sustentáveis**: Florianópolis, Vitória, Curitiba, Brasília, Porto Alegre

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Pandas**: Manipulação e análise de dados
- **NumPy**: Operações numéricas
- **Matplotlib**: Visualizações básicas
- **Seaborn**: Visualizações estatísticas avançadas

## 📚 Referências

- Artigo: "The Role of Data Science in Urban Sustainability" - IEEE Xplore
- Livro: Data Science for Environmental and Sustainability Analysis
- Relatório: World Energy Outlook 2023 - IEA
- Website: [Plataforma de Dados Ambientais da ONU](https://data.unep.org/)
