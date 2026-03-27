"""
Sistema Fuzzy para Avaliação de Qualidade de Produto
Disciplina: Inteligência Artificial
Modelo: Mamdani com Defuzzificação por Centroide

Variáveis de entrada:
    - Variabilidade do processo (0-10)
    - Grau de defeitos (0-10)

Variável de saída:
    - Qualidade final (0-10): Reprovado, Atenção, Aprovado
"""

import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import os

# ==========================================
# 1. DEFINIÇÃO DAS VARIÁVEIS FUZZY
# ==========================================

# Criar as variáveis de entrada
variabilidade = ctrl.Antecedent(np.arange(0, 11, 0.1), 'variabilidade')
defeitos = ctrl.Antecedent(np.arange(0, 11, 0.1), 'defeitos')

# Criar a variável de saída
qualidade = ctrl.Consequent(np.arange(0, 11, 0.1), 'qualidade')

# ==========================================
# 2. DEFINIÇÃO DAS FUNÇÕES DE PERTINÊNCIA
# ==========================================

# Funções de pertinência para VARIABILIDADE DO PROCESSO
# Usando funções triangulares
variabilidade['Baixa'] = fuzz.trimf(variabilidade.universe, [0, 0, 5])
variabilidade['Média'] = fuzz.trimf(variabilidade.universe, [2.5, 5, 7.5])
variabilidade['Alta'] = fuzz.trimf(variabilidade.universe, [5, 10, 10])

# Funções de pertinência para GRAU DE DEFEITOS
# Usando funções triangulares
defeitos['Baixo'] = fuzz.trimf(defeitos.universe, [0, 0, 5])
defeitos['Médio'] = fuzz.trimf(defeitos.universe, [2.5, 5, 7.5])
defeitos['Alto'] = fuzz.trimf(defeitos.universe, [5, 10, 10])

# Funções de pertinência para QUALIDADE FINAL
# Usando funções triangulares
qualidade['Reprovado'] = fuzz.trimf(qualidade.universe, [0, 0, 5])
qualidade['Atenção'] = fuzz.trimf(qualidade.universe, [2.5, 5, 7.5])
qualidade['Aprovado'] = fuzz.trimf(qualidade.universe, [5, 10, 10])

# ==========================================
# 3. DEFINIÇÃO DAS REGRAS FUZZY (Base de Regras)
# ==========================================

# Criar regras com lógica coerente
# Quanto menor variabilidade e defeitos, melhor a qualidade
# Quanto maior variabilidade e defeitos, pior a qualidade

regra1 = ctrl.Rule(variabilidade['Baixa'] & defeitos['Baixo'], qualidade['Aprovado'])
regra2 = ctrl.Rule(variabilidade['Baixa'] & defeitos['Médio'], qualidade['Atenção'])
regra3 = ctrl.Rule(variabilidade['Baixa'] & defeitos['Alto'], qualidade['Atenção'])
regra4 = ctrl.Rule(variabilidade['Média'] & defeitos['Baixo'], qualidade['Atenção'])
regra5 = ctrl.Rule(variabilidade['Média'] & defeitos['Médio'], qualidade['Atenção'])
regra6 = ctrl.Rule(variabilidade['Média'] & defeitos['Alto'], qualidade['Reprovado'])
regra7 = ctrl.Rule(variabilidade['Alta'] & defeitos['Baixo'], qualidade['Atenção'])
regra8 = ctrl.Rule(variabilidade['Alta'] & defeitos['Médio'], qualidade['Reprovado'])
regra9 = ctrl.Rule(variabilidade['Alta'] & defeitos['Alto'], qualidade['Reprovado'])

# ==========================================
# 4. CRIAÇÃO DO SISTEMA FUZZY MAMDANI
# ==========================================

# Criar o sistema de controle com Model Mamdani
sistema_qualidade = ctrl.ControlSystem([
    regra1, regra2, regra3, regra4, regra5, 
    regra6, regra7, regra8, regra9
])

# Criar a simulação
simulacao = ctrl.ControlSystemSimulation(sistema_qualidade)

# ==========================================
# 5. FUNÇÃO PARA AVALIAR QUALIDADE
# ==========================================

def avaliar_qualidade(valor_variabilidade, valor_defeitos):
    """
    Avalia a qualidade de um lote de produtos.
    
    Args:
        valor_variabilidade: Variabilidade do processo (0-10)
        valor_defeitos: Grau de defeitos (0-10)
    
    Returns:
        tuple: (qualidade_numérica, classificação_textual)
    """
    # Definir valores de entrada
    simulacao.input['variabilidade'] = valor_variabilidade
    simulacao.input['defeitos'] = valor_defeitos
    
    # Computar resultado
    simulacao.compute()
    
    # Obter valor de saída
    valor_saida = simulacao.output['qualidade']
    
    # Classificação textual baseada no valor numérico
    if valor_saida < 3.33:
        classificacao = "Reprovado"
    elif valor_saida < 6.67:
        classificacao = "Atenção"
    else:
        classificacao = "Aprovado"
    
    return valor_saida, classificacao

# ==========================================
# 6. TESTES COM CENÁRIOS
# ==========================================

print("=" * 70)
print("SISTEMA FUZZY PARA AVALIAÇÃO DE QUALIDADE DE PRODUTO")
print("=" * 70)
print()

# Cenários de teste
cenarios = [
    {
        'nome': 'Cenário 1: Variabilidade Baixa e Defeitos Baixos',
        'variabilidade': 1.5,
        'defeitos': 1.5
    },
    {
        'nome': 'Cenário 2: Variabilidade Média e Defeitos Médios',
        'variabilidade': 5.0,
        'defeitos': 5.0
    },
    {
        'nome': 'Cenário 3: Variabilidade Alta e Defeitos Altos',
        'variabilidade': 9.0,
        'defeitos': 9.0
    },
    {
        'nome': 'Cenário 4: Variabilidade Alta e Defeitos Médios',
        'variabilidade': 8.5,
        'defeitos': 4.5
    },
    {
        'nome': 'Cenário 5: Variabilidade Baixa e Defeitos Altos',
        'variabilidade': 2.0,
        'defeitos': 8.5
    }
]

# Armazenar resultados para o relatório
resultados_testes = []

# Executar testes
for cenario in cenarios:
    print(f"\n{cenario['nome']}")
    print("-" * 70)
    print(f"  Variabilidade: {cenario['variabilidade']}")
    print(f"  Grau de Defeitos: {cenario['defeitos']}")
    
    # Avaliar qualidade
    qualidade_valor, classificacao = avaliar_qualidade(
        cenario['variabilidade'], 
        cenario['defeitos']
    )
    
    print(f"  Resultado: {qualidade_valor:.2f}")
    print(f"  Classificação: {classificacao}")
    
    # Armazenar resultado
    resultados_testes.append({
        'cenario': cenario['nome'],
        'variabilidade': cenario['variabilidade'],
        'defeitos': cenario['defeitos'],
        'qualidade': qualidade_valor,
        'classificacao': classificacao
    })

print("\n" + "=" * 70)

# ==========================================
# 7. GERAÇÃO DE GRÁFICOS
# ==========================================

# Criar diretório de imagens se não existir
caminho_imagens = 'imagens'
if not os.path.exists(caminho_imagens):
    os.makedirs(caminho_imagens)

# Gráfico 1: Funções de Pertinência - VARIABILIDADE
plt.figure(figsize=(12, 4))

plt.subplot(1, 3, 1)
variabilidade['Baixa'].view()
variabilidade['Média'].view()
variabilidade['Alta'].view()
plt.title('Funções de Pertinência: Variabilidade')
plt.xlabel('Variabilidade do Processo')
plt.ylabel('Grau de Pertinência')
plt.legend(['Baixa', 'Média', 'Alta'], loc='upper right')
plt.ylim([0, 1.1])
plt.grid(True, alpha=0.3)

# Gráfico 2: Funções de Pertinência - DEFEITOS
plt.subplot(1, 3, 2)
defeitos['Baixo'].view()
defeitos['Médio'].view()
defeitos['Alto'].view()
plt.title('Funções de Pertinência: Defeitos')
plt.xlabel('Grau de Defeitos')
plt.ylabel('Grau de Pertinência')
plt.legend(['Baixo', 'Médio', 'Alto'], loc='upper right')
plt.ylim([0, 1.1])
plt.grid(True, alpha=0.3)

# Gráfico 3: Funções de Pertinência - QUALIDADE
plt.subplot(1, 3, 3)
qualidade['Reprovado'].view()
qualidade['Atenção'].view()
qualidade['Aprovado'].view()
plt.title('Funções de Pertinência: Qualidade')
plt.xlabel('Qualidade Final')
plt.ylabel('Grau de Pertinência')
plt.legend(['Reprovado', 'Atenção', 'Aprovado'], loc='upper right')
plt.ylim([0, 1.1])
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(os.path.join(caminho_imagens, 'pertinencia_todas.png'), dpi=300, bbox_inches='tight')
print(f"\n✓ Gráfico salvo: {os.path.join(caminho_imagens, 'pertinencia_todas.png')}")
plt.close()

# Gráfico de Superfície de Decisão
variabilidade_range = np.arange(0, 10.5, 0.5)
defeitos_range = np.arange(0, 10.5, 0.5)
qualidade_range = np.zeros((len(defeitos_range), len(variabilidade_range)))

for i, def_val in enumerate(defeitos_range):
    for j, var_val in enumerate(variabilidade_range):
        qualidade_valor, _ = avaliar_qualidade(var_val, def_val)
        qualidade_range[i, j] = qualidade_valor

fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

X, Y = np.meshgrid(variabilidade_range, defeitos_range)
ax.plot_surface(X, Y, qualidade_range, cmap='viridis', alpha=0.8)

ax.set_xlabel('Variabilidade do Processo')
ax.set_ylabel('Grau de Defeitos')
ax.set_zlabel('Qualidade Final')
ax.set_title('Superfície de Decisão do Sistema Fuzzy')

plt.savefig(os.path.join(caminho_imagens, 'superficie_saida.png'), dpi=300, bbox_inches='tight')
print(f"✓ Gráfico salvo: {os.path.join(caminho_imagens, 'superficie_saida.png')}")
plt.close()

# Gráficos individuais das funções de pertinência
fig, axes = plt.subplots(1, 3, figsize=(15, 4))

# Variabilidade
ax = axes[0]
for label in ['Baixa', 'Média', 'Alta']:
    ax.plot(variabilidade.universe, variabilidade[label].mf, 
            linewidth=2, label=label)
ax.set_title('Funções de Pertinência: Variabilidade', fontsize=12, fontweight='bold')
ax.set_xlabel('Variabilidade')
ax.set_ylabel('Grau de Pertinência')
ax.legend()
ax.grid(True, alpha=0.3)
ax.set_ylim([0, 1.1])

# Defeitos
ax = axes[1]
for label in ['Baixo', 'Médio', 'Alto']:
    ax.plot(defeitos.universe, defeitos[label].mf, 
            linewidth=2, label=label)
ax.set_title('Funções de Pertinência: Defeitos', fontsize=12, fontweight='bold')
ax.set_xlabel('Grau de Defeitos')
ax.set_ylabel('Grau de Pertinência')
ax.legend()
ax.grid(True, alpha=0.3)
ax.set_ylim([0, 1.1])

# Qualidade
ax = axes[2]
for label in ['Reprovado', 'Atenção', 'Aprovado']:
    ax.plot(qualidade.universe, qualidade[label].mf, 
            linewidth=2, label=label)
ax.set_title('Funções de Pertinência: Qualidade', fontsize=12, fontweight='bold')
ax.set_xlabel('Qualidade Final')
ax.set_ylabel('Grau de Pertinência')
ax.legend()
ax.grid(True, alpha=0.3)
ax.set_ylim([0, 1.1])

plt.tight_layout()
plt.savefig(os.path.join(caminho_imagens, 'pertinencia_detalhado.png'), dpi=300, bbox_inches='tight')
print(f"✓ Gráfico salvo: {os.path.join(caminho_imagens, 'pertinencia_detalhado.png')}")
plt.close()

print("\n✓ Todos os gráficos foram gerados com sucesso!")
print("=" * 70)

# ==========================================
# 8. EXPORTAR RESULTADOS PARA O RELATÓRIO
# ==========================================

# Salvar resultados em arquivo CSV para referência
import csv

with open('resultados_testes.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['Cenário', 'Variabilidade', 'Defeitos', 'Qualidade', 'Classificação'])
    writer.writeheader()
    
    contador = 1
    for resultado in resultados_testes:
        writer.writerow({
            'Cenário': f"Cenário {contador}",
            'Variabilidade': f"{resultado['variabilidade']:.1f}",
            'Defeitos': f"{resultado['defeitos']:.1f}",
            'Qualidade': f"{resultado['qualidade']:.2f}",
            'Classificação': resultado['classificacao']
        })
        contador += 1

print("✓ Resultados salvos em 'resultados_testes.csv'")
print("\nProgramação concluída com sucesso!")
