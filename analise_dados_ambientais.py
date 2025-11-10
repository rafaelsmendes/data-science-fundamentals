# ============================================================================
# 1. IMPORTAÇÃO DE BIBLIOTECAS
# ============================================================================
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import warnings

# Configurações de visualização
warnings.filterwarnings('ignore')
try:
    plt.style.use('seaborn-v0_8-darkgrid')
except OSError:
    try:
        plt.style.use('seaborn-darkgrid')
    except OSError:
        plt.style.use('ggplot')
sns.set_palette("husl")
plt.rcParams['figure.figsize'] = (12, 6)
plt.rcParams['font.size'] = 10

# Configuração para exibir gráficos em português
plt.rcParams['font.family'] = 'DejaVu Sans'

print("=" * 80)
print("ANÁLISE DE DADOS AMBIENTAIS PARA SOLUÇÕES SUSTENTÁVEIS NAS CIDADES")
print("=" * 80)
print("\n[1] Importação de bibliotecas concluída com sucesso!")

# ============================================================================
# 2. CARREGAMENTO E EXPLORAÇÃO INICIAL DOS DADOS
# ============================================================================
print("\n[2] Carregando dados...")
try:
    df = pd.read_csv('dados_ambientais.csv')
    print(f"✓ Dados carregados: {df.shape[0]} registros e {df.shape[1]} colunas")
except FileNotFoundError:
    print("✗ Erro: Arquivo 'dados_ambientais.csv' não encontrado!")
    exit(1)

# Exibição inicial dos dados
print("\n--- Primeiras linhas do dataset ---")
print(df.head())
print("\n--- Informações gerais do dataset ---")
print(df.info())
print("\n--- Estatísticas descritivas ---")
print(df.describe())

# ============================================================================
# 3. LIMPEZA E PREPARAÇÃO DOS DADOS
# ============================================================================
print("\n[3] Iniciando limpeza e preparação dos dados...")

# Verificação de valores nulos
print("\n--- Valores nulos por coluna ---")
valores_nulos = df.isnull().sum()
print(valores_nulos)
if valores_nulos.sum() > 0:
    print("⚠ Atenção: Valores nulos encontrados. Serão tratados.")
    df = df.dropna()  # Remove linhas com valores nulos
    print(f"✓ Linhas após remoção de nulos: {df.shape[0]}")

# Verificação de duplicatas
duplicatas = df.duplicated().sum()
print(f"\n--- Duplicatas encontradas: {duplicatas} ---")
if duplicatas > 0:
    df = df.drop_duplicates()
    print(f"✓ Duplicatas removidas. Linhas restantes: {df.shape[0]}")

# Verificação de valores inconsistentes ou negativos em variáveis que não podem ser negativas
print("\n--- Verificando inconsistências nos dados ---")
colunas_positivas = ['consumo_energia_kwh', 'qualidade_ar_aqi', 'residuos_solidos_ton', 
                     'uso_agua_m3', 'populacao', 'area_verde_km2', 'pib_per_capita']

for col in colunas_positivas:
    negativos = (df[col] < 0).sum()
    if negativos > 0:
        print(f"⚠ {col}: {negativos} valores negativos encontrados")
        df = df[df[col] >= 0]

# Verificação de outliers usando IQR (Interquartile Range)
print("\n--- Identificando outliers ---")
def identificar_outliers(df, coluna):
    """Identifica outliers usando o método IQR"""
    Q1 = df[coluna].quantile(0.25)
    Q3 = df[coluna].quantile(0.75)
    IQR = Q3 - Q1
    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR
    outliers = df[(df[coluna] < limite_inferior) | (df[coluna] > limite_superior)]
    return outliers

outliers_encontrados = {}
for col in colunas_positivas:
    outliers = identificar_outliers(df, col)
    if len(outliers) > 0:
        outliers_encontrados[col] = len(outliers)
        print(f"⚠ {col}: {len(outliers)} outliers identificados")

print("\n✓ Limpeza de dados concluída!")

# ============================================================================
# 4. ANÁLISE EXPLORATÓRIA DE DADOS (EDA)
# ============================================================================
print("\n[4] Realizando análise exploratória de dados...")

# Criação de variáveis derivadas para análise
print("\n--- Criando variáveis derivadas ---")
df['consumo_energia_per_capita'] = df['consumo_energia_kwh'] / df['populacao'] * 1000
df['residuos_per_capita'] = df['residuos_solidos_ton'] / df['populacao'] * 1000
df['agua_per_capita'] = df['uso_agua_m3'] / df['populacao']
df['area_verde_per_capita'] = df['area_verde_km2'] / df['populacao'] * 1000000
df['densidade_populacional'] = df['populacao'] / df['area_verde_km2']

# Classificação da qualidade do ar
def classificar_qualidade_ar(aqi):
    """Classifica a qualidade do ar baseado no AQI"""
    if aqi <= 50:
        return 'Boa'
    elif aqi <= 100:
        return 'Moderada'
    elif aqi <= 150:
        return 'Não Saudável para Grupos Sensíveis'
    elif aqi <= 200:
        return 'Não Saudável'
    else:
        return 'Muito Não Saudável'

df['classificacao_ar'] = df['qualidade_ar_aqi'].apply(classificar_qualidade_ar)

print("✓ Variáveis derivadas criadas com sucesso!")

# ============================================================================
# 5. IDENTIFICAÇÃO DE PADRÕES E ANOMALIAS
# ============================================================================
print("\n[5] Identificando padrões e anomalias...")

# Padrões temporais
print("\n--- Análise de tendências temporais ---")
tendencia_energia = df.groupby('ano')['consumo_energia_kwh'].mean()
tendencia_aqi = df.groupby('ano')['qualidade_ar_aqi'].mean()
tendencia_residuos = df.groupby('ano')['residuos_solidos_ton'].mean()

print("\nTendência de consumo energético médio por ano:")
print(tendencia_energia)
print("\nTendência de qualidade do ar (AQI médio) por ano:")
print(tendencia_aqi)
print("\nTendência de resíduos sólidos (toneladas médias) por ano:")
print(tendencia_residuos)

# Identificação de cidades com maior impacto ambiental
print("\n--- Cidades com maior impacto ambiental ---")
df['impacto_ambiental_score'] = (
    df['consumo_energia_per_capita'] / df['consumo_energia_per_capita'].max() +
    df['qualidade_ar_aqi'] / df['qualidade_ar_aqi'].max() +
    df['residuos_per_capita'] / df['residuos_per_capita'].max() -
    df['area_verde_per_capita'] / df['area_verde_per_capita'].max()
)

cidades_maior_impacto = df.groupby('cidade')['impacto_ambiental_score'].mean().sort_values(ascending=False).head(5)
print("\nTop 5 cidades com maior impacto ambiental:")
print(cidades_maior_impacto)

# Cidades mais sustentáveis
cidades_mais_sustentaveis = df.groupby('cidade')['impacto_ambiental_score'].mean().sort_values(ascending=True).head(5)
print("\nTop 5 cidades mais sustentáveis:")
print(cidades_mais_sustentaveis)

# Correlações entre variáveis
print("\n--- Análise de correlações ---")
colunas_correlacao = ['consumo_energia_kwh', 'qualidade_ar_aqi', 'residuos_solidos_ton', 
                      'uso_agua_m3', 'populacao', 'temperatura_media_c', 'pib_per_capita']
matriz_correlacao = df[colunas_correlacao].corr()
print("\nMatriz de correlação (principais variáveis):")
print(matriz_correlacao.round(2))

# ============================================================================
# 6. VISUALIZAÇÕES E GRÁFICOS
# ============================================================================
print("\n[6] Gerando visualizações...")

# Configuração para salvar gráficos
output_dir = 'graficos'
import os
os.makedirs(output_dir, exist_ok=True)

# Gráfico 1: Evolução do consumo energético ao longo dos anos
print("\n--- Gerando gráfico 1: Evolução do consumo energético ---")
fig, ax = plt.subplots(figsize=(14, 6))
for cidade in df['cidade'].unique()[:5]:  # Top 5 cidades
    dados_cidade = df[df['cidade'] == cidade].sort_values('ano')
    ax.plot(dados_cidade['ano'], dados_cidade['consumo_energia_kwh'], 
            marker='o', label=cidade, linewidth=2)
ax.set_xlabel('Ano', fontsize=12, fontweight='bold')
ax.set_ylabel('Consumo Energético (kWh)', fontsize=12, fontweight='bold')
ax.set_title('Evolução do Consumo Energético por Cidade (2020-2022)', 
             fontsize=14, fontweight='bold')
ax.legend(loc='best', fontsize=10)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(f'{output_dir}/01_evolucao_consumo_energia.png', dpi=300, bbox_inches='tight')
print("✓ Gráfico salvo: 01_evolucao_consumo_energia.png")
plt.close()

# Gráfico 2: Qualidade do ar por cidade (média)
print("\n--- Gerando gráfico 2: Qualidade do ar por cidade ---")
qualidade_ar_media = df.groupby('cidade')['qualidade_ar_aqi'].mean().sort_values(ascending=True)
fig, ax = plt.subplots(figsize=(12, 8))
cores = ['green' if x <= 50 else 'yellow' if x <= 100 else 'orange' if x <= 150 else 'red' 
         for x in qualidade_ar_media.values]
ax.barh(qualidade_ar_media.index, qualidade_ar_media.values, color=cores, alpha=0.7)
ax.set_xlabel('AQI Médio (Air Quality Index)', fontsize=12, fontweight='bold')
ax.set_ylabel('Cidade', fontsize=12, fontweight='bold')
ax.set_title('Qualidade do Ar por Cidade (Média 2020-2022)', fontsize=14, fontweight='bold')
ax.axvline(x=50, color='green', linestyle='--', alpha=0.5, label='Boa (≤50)')
ax.axvline(x=100, color='yellow', linestyle='--', alpha=0.5, label='Moderada (≤100)')
ax.legend()
ax.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig(f'{output_dir}/02_qualidade_ar_cidades.png', dpi=300, bbox_inches='tight')
print("✓ Gráfico salvo: 02_qualidade_ar_cidades.png")
plt.close()

# Gráfico 3: Produção de resíduos sólidos vs população
print("\n--- Gerando gráfico 3: Resíduos sólidos vs população ---")
fig, ax = plt.subplots(figsize=(12, 8))
scatter = ax.scatter(df['populacao'], df['residuos_solidos_ton'], 
                     c=df['qualidade_ar_aqi'], s=df['pib_per_capita']/100, 
                     cmap='RdYlGn_r', alpha=0.6, edgecolors='black', linewidth=0.5)
ax.set_xlabel('População', fontsize=12, fontweight='bold')
ax.set_ylabel('Resíduos Sólidos (toneladas)', fontsize=12, fontweight='bold')
ax.set_title('Produção de Resíduos Sólidos vs População\n(cores: AQI, tamanho: PIB per capita)', 
             fontsize=14, fontweight='bold')
cbar = plt.colorbar(scatter, ax=ax)
cbar.set_label('Qualidade do Ar (AQI)', fontsize=10, fontweight='bold')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(f'{output_dir}/03_residuos_vs_populacao.png', dpi=300, bbox_inches='tight')
print("✓ Gráfico salvo: 03_residuos_vs_populacao.png")
plt.close()

# Gráfico 4: Matriz de correlação
print("\n--- Gerando gráfico 4: Matriz de correlação ---")
fig, ax = plt.subplots(figsize=(10, 8))
sns.heatmap(matriz_correlacao, annot=True, cmap='coolwarm', center=0, 
            fmt='.2f', square=True, linewidths=1, cbar_kws={"shrink": 0.8}, ax=ax)
ax.set_title('Matriz de Correlação entre Variáveis Ambientais', 
             fontsize=14, fontweight='bold', pad=20)
plt.tight_layout()
plt.savefig(f'{output_dir}/04_matriz_correlacao.png', dpi=300, bbox_inches='tight')
print("✓ Gráfico salvo: 04_matriz_correlacao.png")
plt.close()

# Gráfico 5: Comparação de indicadores de sustentabilidade
print("\n--- Gerando gráfico 5: Indicadores de sustentabilidade ---")
top_cidades = df['cidade'].unique()[:6]
fig, axes = plt.subplots(2, 2, figsize=(16, 12))

# Consumo de energia per capita
dados_energia = df[df['cidade'].isin(top_cidades)].groupby('cidade')['consumo_energia_per_capita'].mean()
axes[0, 0].bar(dados_energia.index, dados_energia.values, color='steelblue', alpha=0.7)
axes[0, 0].set_title('Consumo de Energia per Capita', fontweight='bold')
axes[0, 0].set_ylabel('kWh per capita')
axes[0, 0].tick_params(axis='x', rotation=45)

# Resíduos per capita
dados_residuos = df[df['cidade'].isin(top_cidades)].groupby('cidade')['residuos_per_capita'].mean()
axes[0, 1].bar(dados_residuos.index, dados_residuos.values, color='coral', alpha=0.7)
axes[0, 1].set_title('Resíduos Sólidos per Capita', fontweight='bold')
axes[0, 1].set_ylabel('kg per capita')
axes[0, 1].tick_params(axis='x', rotation=45)

# Área verde per capita
dados_verde = df[df['cidade'].isin(top_cidades)].groupby('cidade')['area_verde_per_capita'].mean()
axes[1, 0].bar(dados_verde.index, dados_verde.values, color='green', alpha=0.7)
axes[1, 0].set_title('Área Verde per Capita', fontweight='bold')
axes[1, 0].set_ylabel('m² per capita')
axes[1, 0].tick_params(axis='x', rotation=45)

# Qualidade do ar
dados_aqi = df[df['cidade'].isin(top_cidades)].groupby('cidade')['qualidade_ar_aqi'].mean()
cores_aqi = ['green' if x <= 50 else 'yellow' if x <= 100 else 'orange' if x <= 150 else 'red' 
             for x in dados_aqi.values]
axes[1, 1].bar(dados_aqi.index, dados_aqi.values, color=cores_aqi, alpha=0.7)
axes[1, 1].set_title('Qualidade do Ar (AQI Médio)', fontweight='bold')
axes[1, 1].set_ylabel('AQI')
axes[1, 1].tick_params(axis='x', rotation=45)

plt.suptitle('Indicadores de Sustentabilidade por Cidade', 
             fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig(f'{output_dir}/05_indicadores_sustentabilidade.png', dpi=300, bbox_inches='tight')
print("✓ Gráfico salvo: 05_indicadores_sustentabilidade.png")
plt.close()

# Gráfico 6: Evolução temporal de múltiplos indicadores
print("\n--- Gerando gráfico 6: Evolução temporal ---")
fig, axes = plt.subplots(2, 2, figsize=(16, 10))

# Evolução do consumo de energia médio
media_energia = df.groupby('ano')['consumo_energia_kwh'].mean()
axes[0, 0].plot(media_energia.index, media_energia.values, marker='o', linewidth=2, color='steelblue')
axes[0, 0].fill_between(media_energia.index, media_energia.values, alpha=0.3, color='steelblue')
axes[0, 0].set_title('Evolução do Consumo Energético Médio', fontweight='bold')
axes[0, 0].set_xlabel('Ano')
axes[0, 0].set_ylabel('kWh')
axes[0, 0].grid(True, alpha=0.3)

# Evolução da qualidade do ar média
media_aqi = df.groupby('ano')['qualidade_ar_aqi'].mean()
axes[0, 1].plot(media_aqi.index, media_aqi.values, marker='o', linewidth=2, color='red')
axes[0, 1].fill_between(media_aqi.index, media_aqi.values, alpha=0.3, color='red')
axes[0, 1].set_title('Evolução da Qualidade do Ar Média', fontweight='bold')
axes[0, 1].set_xlabel('Ano')
axes[0, 1].set_ylabel('AQI')
axes[0, 1].grid(True, alpha=0.3)

# Evolução dos resíduos sólidos médios
media_residuos = df.groupby('ano')['residuos_solidos_ton'].mean()
axes[1, 0].plot(media_residuos.index, media_residuos.values, marker='o', linewidth=2, color='coral')
axes[1, 0].fill_between(media_residuos.index, media_residuos.values, alpha=0.3, color='coral')
axes[1, 0].set_title('Evolução dos Resíduos Sólidos Médios', fontweight='bold')
axes[1, 0].set_xlabel('Ano')
axes[1, 0].set_ylabel('Toneladas')
axes[1, 0].grid(True, alpha=0.3)

# Evolução da área verde média
media_verde = df.groupby('ano')['area_verde_km2'].mean()
axes[1, 1].plot(media_verde.index, media_verde.values, marker='o', linewidth=2, color='green')
axes[1, 1].fill_between(media_verde.index, media_verde.values, alpha=0.3, color='green')
axes[1, 1].set_title('Evolução da Área Verde Média', fontweight='bold')
axes[1, 1].set_xlabel('Ano')
axes[1, 1].set_ylabel('km²')
axes[1, 1].grid(True, alpha=0.3)

plt.suptitle('Evolução Temporal dos Indicadores Ambientais (2020-2022)', 
             fontsize=16, fontweight='bold', y=0.995)
plt.tight_layout()
plt.savefig(f'{output_dir}/06_evolucao_temporal.png', dpi=300, bbox_inches='tight')
print("✓ Gráfico salvo: 06_evolucao_temporal.png")
plt.close()

print("\n✓ Todas as visualizações foram geradas com sucesso!")

# ============================================================================
# 7. GERAÇÃO DE INSIGHTS E ANÁLISES
# ============================================================================
print("\n[7] Gerando insights e análises...")

# Análise de eficiência energética
print("\n--- INSIGHT 1: Eficiência Energética ---")
eficiencia_energetica = df.groupby('cidade').agg({
    'consumo_energia_kwh': 'mean',
    'pib_per_capita': 'mean',
    'populacao': 'mean'
})
eficiencia_energetica['eficiencia'] = eficiencia_energetica['pib_per_capita'] / (eficiencia_energetica['consumo_energia_kwh'] / eficiencia_energetica['populacao'])
top_eficiencia = eficiencia_energetica.sort_values('eficiencia', ascending=False).head(3)
print("\nTop 3 cidades mais eficientes energeticamente:")
print(top_eficiencia[['eficiencia']])

# Análise de sustentabilidade urbana
print("\n--- INSIGHT 2: Índice de Sustentabilidade Urbana ---")
df['indice_sustentabilidade'] = (
    (df['area_verde_per_capita'] / df['area_verde_per_capita'].max()) * 0.3 +
    (1 - df['qualidade_ar_aqi'] / df['qualidade_ar_aqi'].max()) * 0.3 +
    (1 - df['residuos_per_capita'] / df['residuos_per_capita'].max()) * 0.2 +
    (1 - df['consumo_energia_per_capita'] / df['consumo_energia_per_capita'].max()) * 0.2
)

sustentabilidade_media = df.groupby('cidade')['indice_sustentabilidade'].mean().sort_values(ascending=False)
print("\nTop 5 cidades mais sustentáveis (índice composto):")
print(sustentabilidade_media.head(5))

# Identificação de padrões de consumo
print("\n--- INSIGHT 3: Padrões de Consumo ---")
correlacao_populacao_energia = df['populacao'].corr(df['consumo_energia_kwh'])
correlacao_pib_energia = df['pib_per_capita'].corr(df['consumo_energia_per_capita'])
print(f"\nCorrelação entre população e consumo energético: {correlacao_populacao_energia:.3f}")
print(f"Correlação entre PIB per capita e consumo energético per capita: {correlacao_pib_energia:.3f}")

# Análise de tendências
print("\n--- INSIGHT 4: Tendências Temporais ---")
crescimento_energia = ((df[df['ano'] == 2022]['consumo_energia_kwh'].mean() - 
                       df[df['ano'] == 2020]['consumo_energia_kwh'].mean()) / 
                      df[df['ano'] == 2020]['consumo_energia_kwh'].mean()) * 100
crescimento_residuos = ((df[df['ano'] == 2022]['residuos_solidos_ton'].mean() - 
                        df[df['ano'] == 2020]['residuos_solidos_ton'].mean()) / 
                       df[df['ano'] == 2020]['residuos_solidos_ton'].mean()) * 100
print(f"\nCrescimento médio do consumo energético (2020-2022): {crescimento_energia:.2f}%")
print(f"Crescimento médio dos resíduos sólidos (2020-2022): {crescimento_residuos:.2f}%")

# ============================================================================
# 8. EXPORTAÇÃO DE RESULTADOS
# ============================================================================
print("\n[9] Exportando resultados...")

# Salvar dataset processado
df.to_csv('dados_ambientais_processados.csv', index=False)
print("✓ Dataset processado salvo: dados_ambientais_processados.csv")

# Salvar relatório de estatísticas
with open('relatorio_estatisticas.txt', 'w', encoding='utf-8') as f:
    f.write("=" * 80 + "\n")
    f.write("RELATÓRIO DE ESTATÍSTICAS - ANÁLISE DE DADOS AMBIENTAIS\n")
    f.write("=" * 80 + "\n\n")
    f.write("ESTATÍSTICAS DESCRITIVAS\n")
    f.write("-" * 80 + "\n")
    f.write(str(df.describe()))
    f.write("\n\n")
    f.write("CORRELAÇÕES PRINCIPAIS\n")
    f.write("-" * 80 + "\n")
    f.write(str(matriz_correlacao))
    f.write("\n\n")
    f.write("TOP 5 CIDADES MAIS SUSTENTÁVEIS\n")
    f.write("-" * 80 + "\n")
    f.write(str(sustentabilidade_media.head(5)))

print("✓ Relatório de estatísticas salvo: relatorio_estatisticas.txt")

# ============================================================================
# 9. CONCLUSÃO
# ============================================================================
print("\n" + "=" * 80)
print("ANÁLISE CONCLUÍDA COM SUCESSO!")
print("=" * 80)
print("\nResumo da análise:")
print(f"- Total de registros analisados: {len(df)}")
print(f"- Total de cidades analisadas: {df['cidade'].nunique()}")
print(f"- Período analisado: {df['ano'].min()} - {df['ano'].max()}")
print(f"- Gráficos gerados: 6")
print(f"- Diretório de gráficos: {output_dir}/")
print("\n✓ Todos os arquivos foram gerados e salvos com sucesso!")
print("\n" + "=" * 80)

