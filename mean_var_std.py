import numpy as np

def calculate(list):
    """
    calcula a média, variância, desvio, máximo, mínimo e soma para colunas, linhas e total de uma matriz 3x3
    """
    
    #validação
    if len(list) != 9:
        raise ValueError('List must contain nine numbers.')
    
    #converte a lista em matriz
    arr = np.array(list).reshape(3, 3)

    #calculando estatísticas
    mean_cols = np.mean(arr, axis=0).tolist()
    mean_rows = np.mean(arr, axis=1).tolist()
    mean_all  = float(np.mean(arr))

    var_cols = np.var(arr, axis=0).tolist()
    var_rows = np.var(arr, axis=1).tolist()
    var_all  = float(np.var(arr))

    std_cols = np.std(arr, axis=0).tolist()
    std_rows = np.std(arr, axis=1).tolist()
    std_all  = float(np.std(arr))

    max_cols = np.max(arr, axis=0).tolist()
    max_rows = np.max(arr, axis=1).tolist()
    max_all  = int(np.max(arr))

    min_cols = np.min(arr, axis=0).tolist()
    min_rows = np.min(arr, axis=1).tolist()
    min_all  = int(np.min(arr))

    sum_cols = np.sum(arr, axis=0).tolist()
    sum_rows = np.sum(arr, axis=1).tolist()
    sum_all  = int(np.sum(arr))

    #esturura de saída
    calculations = {
        'mean': [mean_cols, mean_rows, mean_all],
        'variance': [var_cols, var_rows, var_all],
        'standard deviation': [std_cols, std_rows, std_all],
        'max': [max_cols, max_rows, max_all],
        'min': [min_cols, min_rows, min_all],
        'sum': [sum_cols, sum_rows, sum_all]
    }

    return calculations
    from pprint import pprint
    pprint(calculate([0,1,2,3,4,5,6,7,8]))