import numpy as np

def calculate_metrics(tp, tn, fp, fn):
    """
    Calcula as principais métricas de avaliação para modelos de classificação.

    Args:
        tp (int): True Positives (Verdadeiros Positivos)
        tn (int): True Negatives (Verdadeiros Negativos)
        fp (int): False Positives (Falsos Positivos)
        fn (int): False Negatives (Falsos Negativos)

    Returns:
        dict: Um dicionário contendo os valores das métricas.
    """
    # Total de elementos
    n = tp + tn + fp + fn

    # Acurácia
    # Fórmula: (VP + VN) / N
    accuracy = (tp + tn) / n if n > 0 else 0

    # Sensibilidade (Recall)
    # Fórmula: VP / (VP + FN)
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0

    # Especificidade
    # Fórmula: VN / (FP + VN)
    specificity = tn / (fp + tn) if (fp + tn) > 0 else 0

    # Precisão
    # Fórmula: VP / (VP + FP)
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0

    # F-score
    # Fórmula: 2 * (Precisão * Sensibilidade) / (Precisão + Sensibilidade)
    if (precision + recall) > 0:
        f_score = 2 * (precision * recall) / (precision + recall)
    else:
        f_score = 0

    return {
        "Acurácia": accuracy,
        "Sensibilidade (Recall)": recall,
        "Especificidade": specificity,
        "Precisão": precision,
        "F-score": f_score
    }

if __name__ == "__main__":
    print("\n--- Cenário: Diagnóstico de Câncer (Alta Criticidade) ---")
    print("\nConsiderando um modelo que tenta diagnosticar câncer. Aqui, um Falso Negativo (FN) é extremamente crítico.\n")

    # Exemplo de Matriz de Confusão para um cenário de alta criticidade (diagnóstico de câncer)
    # VP: Pacientes com câncer corretamente diagnosticados
    # VN: Pacientes sem câncer corretamente diagnosticados
    # FP: Pacientes sem câncer diagnosticados com câncer (falso alarme)
    # FN: Pacientes com câncer diagnosticados como saudáveis (erro grave)

    # Cenário 1: Modelo com alta sensibilidade, mas menor precisão
    # Prioriza não perder casos de câncer, aceitando mais falsos positivos
    tp1 = 95  # Verdadeiros Positivos (Câncer detectado corretamente)
    tn1 = 900 # Verdadeiros Negativos (Saudável detectado corretamente)
    fp1 = 50  # Falsos Positivos (Saudável diagnosticado com câncer - alarme falso)
    fn1 = 5   # Falsos Negativos (Câncer não detectado - ERRO GRAVE)

    print("\nMatriz de Confusão 1 (Modelo A - Alta Sensibilidade):")
    print(f"  Verdadeiros Positivos (VP): {tp1}")
    print(f"  Verdadeiros Negativos (VN): {tn1}")
    print(f"  Falsos Positivos (FP): {fp1}")
    print(f"  Falsos Negativos (FN): {fn1}")

    metrics1 = calculate_metrics(tp1, tn1, fp1, fn1)
    for metric, value in metrics1.items():
        print(f"  {metric}: {value:.4f}")

    # Cenário 2: Modelo com alta precisão, mas menor sensibilidade
    # Prioriza que, quando ele diz que é câncer, realmente é, mas pode perder casos
    tp2 = 80  # Verdadeiros Positivos
    tn2 = 940 # Verdadeiros Negativos
    fp2 = 10  # Falsos Positivos
    fn2 = 20  # Falsos Negativos (ainda um erro grave, mas menos que o modelo 1)

    print("\nMatriz de Confusão 2 (Modelo B - Alta Precisão):")
    print(f"  Verdadeiros Positivos (VP): {tp2}")
    print(f"  Verdadeiros Negativos (VN): {tn2}")
    print(f"  Falsos Positivos (FP): {fp2}")
    print(f"  Falsos Negativos (FN): {fn2}")

    metrics2 = calculate_metrics(tp2, tn2, fp2, fn2)
    for metric, value in metrics2.items():
        print(f"  {metric}: {value:.4f}")

    print("\n--- Análise Crítica ---")
    print("No cenário de diagnóstico de câncer, a Sensibilidade (Recall) é frequentemente a métrica mais crítica, pois um Falso Negativo (não detectar um câncer existente) pode ter consequências fatais. O Modelo A, com Sensibilidade de 0.9524, é preferível ao Modelo B (0.8000), mesmo que tenha uma Precisão ligeiramente menor. A escolha da métrica ideal depende diretamente do custo associado a cada tipo de erro.")
