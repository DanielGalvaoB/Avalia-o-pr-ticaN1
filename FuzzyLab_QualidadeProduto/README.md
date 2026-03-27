# FuzzyLab - Sistema Fuzzy de Avaliação de Qualidade

## 📋 Resumo do Projeto

Este é um **sistema fuzzy completo** (Modelo Mamdani) para avaliação de qualidade de produtos, desenvolvido em Python com scikit-fuzzy. O projeto é pronto para uso em avaliação prática de Inteligência Artificial.


## Dupla
> - `Daniel Galvão` 
> - `Diego Cordeiro`
---

## 📁 Estrutura do Projeto

```
FuzzyLab_QualidadeProduto/
├── codigo/
│   ├── controlador_fuzzy.py      ← Código principal do sistema
│   └── EXPLICACAO_CODIGO.md      ← Documentação técnica detalhada
├── relatorio/
│   └── relatorio_fuzzy.md        ← Relatório técnico (5 páginas)
├── imagens/
│   ├── pertinencia_todas.png     ← Funções de pertinência (síntese)
│   ├── pertinencia_detalhado.png ← Funções de pertinência (detalhado)
│   └── superficie_saida.png      ← Superfície 3D de decisão
├── resultados_testes.csv         ← Tabela de resultados (CSV)
└── README.md                      ← Este arquivo
```

---

## 🚀 Como Executar

### Pré-requisitos

```bash
pip install numpy matplotlib scikit-fuzzy
```

### Executar o Sistema

```bash
cd codigo
python controlador_fuzzy.py
```

**Saída esperada:**
```
======================================================================
SISTEMA FUZZY PARA AVALIAÇÃO DE QUALIDADE DE PRODUTO
======================================================================

Cenário 1: Variabilidade Baixa e Defeitos Baixos
----------------------------------------------------------------------
  Resultado: 8.25
  Classificação: Aprovado

[... 4 cenários adicionais ...]

✓ Gráfico salvo: imagens\pertinencia_todas.png
✓ Gráfico salvo: imagens\superficie_saida.png
✓ Gráfico salvo: imagens\pertinencia_detalhado.png
✓ Resultados salvos em 'resultados_testes.csv'

Programação concluída com sucesso!
```

---

## 📊 Resultados dos Testes

| Cenário | Variabilidade | Defeitos | Qualidade | Classificação |
|---|---|---|---|---|
| 1 | 1.5 (Baixa) | 1.5 (Baixo) | 8.25 | **Aprovado** |
| 2 | 5.0 (Média) | 5.0 (Médio) | 5.00 | **Atenção** |
| 3 | 9.0 (Alta) | 9.0 (Alto) | 1.72 | **Reprovado** |
| 4 | 8.5 (Alta) | 4.5 (Médio) | 2.22 | **Reprovado** |
| 5 | 2.0 (Baixa) | 8.5 (Alto) | 5.00 | **Atenção** |

✓ Todos os testes passaram com comportamento esperado

---

## 🔧 Componentes do Sistema

### 1. Variáveis Fundamentais

**Entradas:**
- **Variabilidade do Processo** (0-10): Mede consistência do processo
- **Grau de Defeitos** (0-10): Quantifica defeitos encontrados

**Saída:**
- **Qualidade Final** (0-10): Classificada em 3 níveis

### 2. Funções de Pertinência

Tipo: **Triangular** com cobertura uniforme  
Termos por variável: **3** (Baixa/Médio/Alta)  
Total de funções: **9**

### 3. Base de Regras

Total de regras: **9** (matriz 3×3 completa)  
Operador AND: **Mínimo (min)**  
Operador OR: **Máximo (max)**  
Tipo de implicação: **Mamdani**

### 4. Método de Defuzzificação

Método: **Centroide** (Center of Gravity)  
Fórmula: `y* = Σ(µ·x) / Σ(µ)`  
Precisão: Contínua e suave

---

## 📈 Visualizações Geradas

### 1. pertinencia_todas.png
3 gráficos lado a lado mostrando as funções de pertinência de todas as variáveis.

### 2. pertinencia_detalhado.png
Gráficos individuais detalhados com linhas claras para cada função.

### 3. superficie_saida.png
Gráfico 3D da superfície de decisão mostrando como a qualidade varia com as duas entradas.

---

## 📖 Documentação

### `relatorio_fuzzy.md` (Relatório Técnico)

Conteúdo completo:
1. Introdução e descrição do problema
2. Justificativa do uso de lógica fuzzy
3. Variáveis linguísticas e universos de discurso
4. Funções de pertinência (teórico + gráficos)
5. Base de regras fuzzy (9 regras detalhadas)
6. Processo de inferência Mamdani
7. Defuzzificação (método centroide)
8. Resultados dos testes (tabela + interpretação)
9. Análise e discussão
10. Limitações e sugestões de melhorias
11. Conclusões

**Tamanho:** ~5 páginas (aproximadamente)

### `EXPLICACAO_CODIGO.md`

Documentação técnica linha por linha:
- Explicação de cada seção do código
- Conceitos fuzzy fundamentais
- Exemplos práticos de funcionamento
- Estrutura interna do sistema
- Extensões possíveis

---

## 🎯 Requisitos Atendidos

✅ **Implementação em Python** com scikit-fuzzy  
✅ **Funções de pertinência triangulares** bem definidas  
✅ **Base de 9 regras** completa e coerente  
✅ **Modelo Mamdani** com operadores AND=min, OR=max  
✅ **Defuzzificação por centroide**  
✅ **5 cenários de teste** com interpretação  
✅ **3 gráficos de funções** de pertinência  
✅ **Gráfico de superfície** de decisão 3D  
✅ **Estrutura de pastas** organizada  
✅ **Relatório técnico** de 5 páginas  
✅ **Explicação do código** detalhada  
✅ **Código sem erros** pronto para execução  

---

## 💡 Como Usar o Sistema em Produção

### Exemplo 1: Avaliar um lote específico

```python
from codigo.controlador_fuzzy import avaliar_qualidade

# Importar a função (ou copiar para seu código)
variabilidade = 3.2  # Variabilidade medida
defeitos = 2.5       # Defeitos contados

qualidade, classe = avaliar_qualidade(variabilidade, defeitos)
print(f"Qualidade: {qualidade:.2f}")
print(f"Decisão: {classe}")

# Saída esperada:
# Qualidade: 7.15
# Decisão: Aprovado
```

### Exemplo 2: Processar múltiplos lotes

```python
dados_lotes = [
    (1.0, 0.5),
    (5.5, 5.5),
    (9.5, 8.0),
]

for var, def in dados_lotes:
    qual, decisao = avaliar_qualidade(var, def)
    print(f"Lote: var={var}, def={def} → {decisao} ({qual:.2f})")
```

---

## 🔍 Validação

O sistema foi testado com:
- ✓ 5 cenários extremos e intermediários
- ✓ Verificação de monotonia
- ✓ Verificação de continuidade
- ✓ Verificação de coerência lógica
- ✓ Geração de gráficos de alta qualidade

**Status:** ✅ Pronto para avaliação

---

## 🛠️ Personalizações Possíveis

### Adicionar mais regras
Editar a seção "Definição das Regras Fuzzy" no código

### Ajustar funções de pertinência
Modificar os pontos triangulares:
```python
variabilidade['Baixa'] = fuzz.trimf(variabilidade.universe, [0, 0, 5])
                                                               ↑  ↑  ↑
                                                    Início, Pico, Fim
```

### Adicionar mais variáveis de entrada
Duplicar a lógica de `variabilidade` para novas variáveis

### Usar diferentes funções
Tentar funções trapezoidais ou gaussianas:
```python
# Ao invés de trimf
qualidade['Aprovado'] = fuzz.trapmf(...)  # Trapezoidal
qualidade['Aprovado'] = fuzz.gaussmf(...) # Gaussiana
```

---

## 📞 Suporte Técnico

### Erro: ModuleNotFoundError: No module named 'skfuzzy'

**Solução:**
```bash
pip install scikit-fuzzy
```

### Erro: As imagens não foram geradas

**Verifique:**
- Permissão de escrita no diretório `imagens/`
- Matplotlib instalado: `pip install matplotlib`
- Execute novamente o script

### O sistema retorna valores inesperados

**Verifique:**
- Valores de entrada estão no intervalo [0, 10]?
- As funções de pertinência foram inicializadas corretamente?
- Execute: `python controlador_fuzzy.py` novamente

---

## 📚 Referências Técnicas

1. **Zadeh, L.A. (1965)** - Fuzzy Sets (paper original)
2. **Mamdani & Assilian (1975)** - Fuzzy Logic Controller (base do modelo)
3. **Ross, T.J. (2010)** - Fuzzy Logic with Engineering Applications
4. **scikit-fuzzy** - Documentação da biblioteca

---

## 📎 Informações do Projeto

- **Disciplina:** Inteligência Artificial
- **Data:** 27 de Março de 2026
- **Tema:** Lógica Fuzzy - Avaliação de Qualidade
- **Modelo:** Mamdani com Defuzzificação Centroide
- **Status:** ✅ Completo e Pronto para Avaliação

---

## ✨ Destaques

🎓 **Educacional**: Código bem comentado, fácil de entender e modificar  
🔧 **Prático**: Pronto para usar em aplicações reais  
📊 **Visual**: Gráficos profissionais gerados automaticamente  
📖 **Documentado**: Relatório técnico e explicação de código completos  
✅ **Testado**: 5 cenários validam todo comportamento do sistema  

---

**Projeto desenvolvido com sucesso! 🚀**

Para dúvidas ou sugestões, consulte a documentação técnica incluída ou modifique o código conforme necessário.
