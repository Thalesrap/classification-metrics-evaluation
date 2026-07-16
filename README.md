# 📊 Avaliação de Modelos de Classificação: Métricas Essenciais

> **A precisão é inegociável.** Este projeto implementa uma calculadora de métricas de avaliação para modelos de classificação, focando na compreensão e aplicação de Acurácia, Sensibilidade (Recall), Especificidade, Precisão e F-score. A análise é contextualizada em um cenário de alta criticidade: o diagnóstico de câncer, onde a escolha da métrica correta pode ser a diferença entre a vida e a morte.

---

## 🎯 Objetivos do Projeto

1.  **Cálculo Fundamental:** Desenvolver funções Python para calcular as métricas de avaliação de modelos de classificação a partir de uma matriz de confusão.
2.  **Análise Crítica:** Contextualizar a importância de cada métrica em cenários de alta criticidade, como o diagnóstico médico.
3.  **Documentação Estruturada:** Fornecer um guia claro e técnico sobre como interpretar os resultados e a relevância de cada métrica.

---

## 🛠️ Stack Tecnológico

| Componente | Escolha Técnica | Justificativa Arquitetural |
|:---|:---|:---|
| **Linguagem** | Python | Padrão da indústria para Machine Learning e análise de dados, com excelente suporte para operações matemáticas. |
| **Manipulação de Dados** | NumPy | Utilizado para operações numéricas eficientes, embora o script seja puramente baseado em aritmética básica para demonstrar os fundamentos. |

---

## 🧠 Metodologia: Desvendando a Matriz de Confusão

Para avaliar um modelo de classificação, partimos da **Matriz de Confusão**, que sumariza o desempenho do modelo comparando as previsões com os valores reais. Os quatro pilares dessa matriz são:

*   **Verdadeiros Positivos (VP / TP):** Casos positivos corretamente identificados.
*   **Verdadeiros Negativos (VN / TN):** Casos negativos corretamente identificados.
*   **Falsos Positivos (FP):** Casos negativos incorretamente identificados como positivos (Erro Tipo I).
*   **Falsos Negativos (FN):** Casos positivos incorretamente identificados como negativos (Erro Tipo II).

A partir desses valores, calculamos as métricas:

| Método | Fórmula | Descrição | Cenário de Alta Criticidade |
|:---|:---|:---|:---|
| **Acurácia** | $(VP + VN) / N$ | Proporção de previsões corretas sobre o total de casos. | Pode ser enganosa em datasets desbalanceados. Um modelo com 99% de acurácia pode ser inútil se falhar em 100% dos casos positivos raros. |
| **Sensibilidade (Recall)** | $VP / (VP + FN)$ | Capacidade do modelo de identificar corretamente todos os casos positivos reais. | **CRÍTICA** no diagnóstico de câncer. Um alto Recall significa poucos Falsos Negativos (FN), ou seja, poucos casos de câncer são perdidos. |
| **Especificidade** | $VN / (FP + VN)$ | Capacidade do modelo de identificar corretamente todos os casos negativos reais. | Importante para evitar alarmes falsos excessivos, que podem gerar ansiedade e custos desnecessários em exames adicionais. |
| **Precisão** | $VP / (VP + FP)$ | Proporção de previsões positivas que são realmente corretas. | Relevante quando o custo de um Falso Positivo é alto (ex: tratamento desnecessário). |
| **F-score** | $2 \times (P \times S) / (P + S)$ | Média harmônica entre Precisão e Sensibilidade. | Útil quando há um equilíbrio desejado entre Precisão e Sensibilidade, especialmente em classes desbalanceadas. |

---

## 🔬 Cenário de Análise: Diagnóstico de Câncer

No contexto de diagnóstico de câncer, a escolha da métrica mais relevante é uma decisão de **engenharia de risco**. Um **Falso Negativo (FN)** – um paciente com câncer sendo diagnosticado como saudável – pode ter consequências fatais. Portanto, a **Sensibilidade (Recall)** é frequentemente a métrica de maior peso.

Consideramos dois modelos hipotéticos:

### Matriz de Confusão 1 (Modelo A - Alta Sensibilidade)

*   **Verdadeiros Positivos (VP):** 95
*   **Verdadeiros Negativos (VN):** 900
*   **Falsos Positivos (FP):** 50
*   **Falsos Negativos (FN):** 5

| Métrica | Valor |
|:---|:---|
| Acurácia | 0.9476 |
| Sensibilidade (Recall) | **0.9500** |
| Especificidade | 0.9474 |
| Precisão | 0.6552 |
| F-score | 0.7755 |

### Matriz de Confusão 2 (Modelo B - Alta Precisão)

*   **Verdadeiros Positivos (VP):** 80
*   **Verdadeiros Negativos (VN):** 940
*   **Falsos Positivos (FP):** 10
*   **Falsos Negativos (FN):** 20

| Métrica | Valor |
|:---|:---|
| Acurácia | 0.9714 |
| Sensibilidade (Recall) | 0.8000 |
| Especificidade | **0.9895** |
| Precisão | **0.8889** |
| F-score | 0.8421 |

### Análise Crítica

O **Modelo A**, apesar de ter uma Precisão e F-score menores, apresenta uma **Sensibilidade (Recall) significativamente maior (0.9500 vs 0.8000)**. Isso significa que ele erra menos ao classificar um paciente com câncer como saudável. Em um cenário onde o custo de um Falso Negativo é altíssimo, o Modelo A é o mais adequado, pois minimiza o risco de não detectar a doença. O aumento de Falsos Positivos (FP) no Modelo A (50 vs 10) é um trade-off aceitável, pois um diagnóstico falso-positivo pode ser corrigido com exames adicionais, enquanto um falso-negativo pode levar à progressão da doença sem tratamento.

---

## 🚀 Como Executar (Reproducibilidade)

Para auditar e executar o script:

1.  **Pré-requisitos:** Certifique-se de ter Python 3 instalado.
2.  **Download:** Baixe o arquivo `classification_metrics.py` deste repositório.
3.  **Execução:** Abra um terminal no diretório do arquivo e execute:
    ```bash
    python3 classification_metrics.py
    ```

O script imprimirá no console os resultados das métricas para os dois cenários de matriz de confusão, juntamente com a análise crítica.

---

## 👨‍💻 Autor

Desenvolvido e arquitetado sob a filosofia de governança "Human-in-the-Loop". A máquina é o motor bruto, o humano é o validador ético final.

*Projeto submetido como requisito do desafio de Métricas de Avaliação de Modelos de Classificação.*
