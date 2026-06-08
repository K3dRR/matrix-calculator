def is_square(matrix):
    """Проверяет, квадратная ли матрица"""
    return matrix.rows == matrix.cols


def is_compatible_for_addition(A, B):
    """Проверяет, можно ли сложить матрицы"""
    return A.rows == B.rows and A.cols == B.cols


def is_compatible_for_multiplication(A, B):
    """Проверяет, можно ли умножить матрицы"""
    return A.cols == B.rows


def parse_matrix_from_string(matrix_str):
    """
    Преобразует строку вида "1 2;3 4" или "[[1,2],[3,4]]" в список списков
    """
    matrix_str = matrix_str.strip()

    # Формат: "1 2;3 4"
    if ';' in matrix_str:
        rows = matrix_str.split(';')
        data = []
        for row in rows:
            numbers = [float(x) for x in row.strip().split()]
            data.append(numbers)
        return data

    # Формат: "[[1,2],[3,4]]"
    if matrix_str.startswith('[['):
        import json
        data = json.loads(matrix_str)
        return data

    raise ValueError("Неверный формат ввода. Используйте: '1 2;3 4' или '[[1,2],[3,4]]'")