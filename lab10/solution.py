import numpy as np

def make_table(rows, columns):
    return [[i for i in range(columns)] for _ in range(rows)]

def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    return [row[column_start:column_stop] for row in matrix[row_start:row_stop]]

def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    new_matrix = [row[:] for row in matrix]
    for i in range(row_start, row_stop):
        for j in range(column_start, column_stop):
            new_matrix[i][j] = value
    return new_matrix

def matrix_vector_product(matrix, vector):
    return np.array(matrix) @ np.array(vector)

def matrix_multiply(left, right):
    return np.array(left) @ np.array(right)

def transpose_matrix(matrix):
    return np.array(matrix).T.tolist()

def solve_system(matrix, vector):
    result = np.linalg.solve(np.array(matrix), np.array(vector))
    return [round(x, 6) for x in result]

def tensor_channel_mean(tensor):
    return np.mean(np.array(tensor), axis=-1).tolist()

def point_distance(first, second):
    return round(float(np.linalg.norm(np.array(second) - np.array(first))), 6)

