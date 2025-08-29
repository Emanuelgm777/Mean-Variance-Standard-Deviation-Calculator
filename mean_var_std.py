import numpy as np

def calculate(lst):
    """
    Calcula mean, variance, standard deviation, max, min y sum
    a lo largo de columnas (axis=0), filas (axis=1) y matriz aplanada.
    Entrada: lista de 9 dígitos.
    Retorna: dict con listas (no arrays) en el formato requerido.
    """
    if len(lst) != 9:
        raise ValueError("List must contain nine numbers.")

    a = np.array(lst).reshape(3, 3)

    # Columnas (axis=0), Filas (axis=1), Total (flatten)
    mean_col = np.mean(a, axis=0).tolist()
    mean_row = np.mean(a, axis=1).tolist()
    mean_all = float(np.mean(a))

    var_col = np.var(a, axis=0).tolist()
    var_row = np.var(a, axis=1).tolist()
    var_all = float(np.var(a))

    std_col = np.std(a, axis=0).tolist()
    std_row = np.std(a, axis=1).tolist()
    std_all = float(np.std(a))

    max_col = np.max(a, axis=0).tolist()
    max_row = np.max(a, axis=1).tolist()
    max_all = int(np.max(a))

    min_col = np.min(a, axis=0).tolist()
    min_row = np.min(a, axis=1).tolist()
    min_all = int(np.min(a))

    sum_col = np.sum(a, axis=0).tolist()
    sum_row = np.sum(a, axis=1).tolist()
    sum_all = int(np.sum(a))

    return {
        'mean': [mean_col, mean_row, mean_all],
        'variance': [var_col, var_row, var_all],
        'standard deviation': [std_col, std_row, std_all],
        'max': [max_col, max_row, max_all],
        'min': [min_col, min_row, min_all],
        'sum': [sum_col, sum_row, sum_all],
    }


# Self-test rápido
if __name__ == "__main__":
    example = [0,1,2,3,4,5,6,7,8]
    result = calculate(example)
    assert result['mean'][0] == [3.0, 4.0, 5.0]
    assert result['mean'][1] == [1.0, 4.0, 7.0]
    assert abs(result['mean'][2] - 4.0) < 1e-12
    assert result['max'][2] == 8 and result['min'][2] == 0
    print("Self-test OK.")
