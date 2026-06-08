class Matrix:
    def __init__(self, data):
        if not data or not data[0]:
            raise ValueError("Матрица не может быть пустой")

        # Проверка, что все строки имеют одинаковую длину
        rows = len(data)
        cols = len(data[0])
        for row in data:
            if len(row) != cols:
                raise ValueError("Все строки матрицы должны иметь одинаковую длину")

        self.data = data
        self.rows = rows
        self.cols = cols
        self.shape = (rows, cols)

    def __str__(self):
        result = ""
        for row in self.data:
            result += " ".join(f"{x:6.2f}" if isinstance(x, float) else f"{x:6}" for x in row)
            result += "\n"
        return result

    @staticmethod
    def add(A, B):
        """Сложение двух матриц"""
        if A.rows != B.rows or A.cols != B.cols:
            raise ValueError("Матрицы должны быть одинакового размера для сложения")

        result_data = [
            [A.data[i][j] + B.data[i][j] for j in range(A.cols)]
            for i in range(A.rows)
        ]
        return Matrix(result_data)

    @staticmethod
    def subtract(A, B):
        """Вычитание двух матриц (A - B)"""
        if A.rows != B.rows or A.cols != B.cols:
            raise ValueError("Матрицы должны быть одинакового размера для вычитания")

        result_data = [
            [A.data[i][j] - B.data[i][j] for j in range(A.cols)]
            for i in range(A.rows)
        ]
        return Matrix(result_data)

    @staticmethod
    def multiply(A, B):
        """Умножение двух матриц"""
        if A.cols != B.rows:
            raise ValueError(f"Нельзя умножить: столбцов A ({A.cols}) != строк B ({B.rows})")

        result_data = [
            [
                sum(A.data[i][k] * B.data[k][j] for k in range(A.cols))
                for j in range(B.cols)
            ]
            for i in range(A.rows)
        ]
        return Matrix(result_data)

    @staticmethod
    def transpose(A):
        """Транспонирование матрицы"""
        result_data = [
            [A.data[i][j] for i in range(A.rows)]
            for j in range(A.cols)
        ]
        return Matrix(result_data)

    @staticmethod
    def determinant(A):
        """Вычисление определителя (только для квадратных матриц)"""
        if A.rows != A.cols:
            raise ValueError("Определитель можно вычислить только для квадратной матрицы")

        # Для матрицы 1x1
        if A.rows == 1:
            return A.data[0][0]

        # Для матрицы 2x2
        if A.rows == 2:
            return A.data[0][0] * A.data[1][1] - A.data[0][1] * A.data[1][0]

        # Для матриц 3x3 и больше
        det = 0
        for j in range(A.cols):
            minor = Matrix.minor(A, 0, j)
            cofactor = ((-1) ** j) * Matrix.determinant(minor)
            det += A.data[0][j] * cofactor
        return det

    @staticmethod
    def minor(A, row, col):
        """Возвращает минор матрицы (удаляет указанную строку и столбец)"""
        result_data = [
            [A.data[i][j] for j in range(A.cols) if j != col]
            for i in range(A.rows) if i != row
        ]
        return Matrix(result_data)

    @staticmethod
    def inverse(A):
        """Обратная матрица"""
        det = Matrix.determinant(A)
        if det == 0:
            raise ValueError("Матрица вырожденная, обратной не существует")

        if A.rows == 1:
            return Matrix([[1 / A.data[0][0]]])

        if A.rows == 2:
            a, b = A.data[0][0], A.data[0][1]
            c, d = A.data[1][0], A.data[1][1]
            result_data = [
                [d / det, -b / det],
                [-c / det, a / det]
            ]
            return Matrix(result_data)

        cofactors = []
        for i in range(A.rows):
            cofactor_row = []
            for j in range(A.cols):
                minor = Matrix.minor(A, i, j)
                cofactor = ((-1) ** (i + j)) * Matrix.determinant(minor)
                cofactor_row.append(cofactor)
            cofactors.append(cofactor_row)

        adjugate = Matrix.transpose(Matrix(cofactors))

        result_data = [
            [adjugate.data[i][j] / det for j in range(A.cols)]
            for i in range(A.rows)
        ]
        return Matrix(result_data)

    @staticmethod
    def power(A, exponent):
        """Возведение матрицы в степень (только для квадратных матриц)"""
        if A.rows != A.cols:
            raise ValueError("Возведение в степень возможно только для квадратной матрицы")

        if not isinstance(exponent, int) or exponent < 0:
            raise ValueError("Степень должна быть неотрицательным целым числом")

        if exponent == 0:
            # Единичная матрица
            result_data = [[1 if i == j else 0 for j in range(A.cols)] for i in range(A.rows)]
            return Matrix(result_data)

        if exponent == 1:
            return Matrix([row[:] for row in A.data])  # Копия

        # Быстрое возведение в степень (бинарный метод)
        result = Matrix.power(A, 0)  # Единичная матрица
        base = Matrix([row[:] for row in A.data])  # Копия
        exp = exponent

        while exp > 0:
            if exp & 1:  # Если нечётная степень
                result = Matrix.multiply(result, base)
            base = Matrix.multiply(base, base)
            exp >>= 1  # Деление на 2

        return result

    @staticmethod
    def rank(A):
        """Вычисление ранга матрицы (методом Гаусса)"""
        matrix = [row[:] for row in A.data]
        rows = A.rows
        cols = A.cols
        rank = 0

        for col in range(cols):
            pivot_row = -1
            for row in range(rank, rows):
                if abs(matrix[row][col]) > 1e-10:  # Не ноль
                    pivot_row = row
                    break

            if pivot_row == -1:
                continue

            matrix[rank], matrix[pivot_row] = matrix[pivot_row], matrix[rank]

            for row in range(rank + 1, rows):
                if abs(matrix[row][col]) > 1e-10:
                    factor = matrix[row][col] / matrix[rank][col]
                    for k in range(col, cols):
                        matrix[row][k] -= factor * matrix[rank][k]

            rank += 1

        return rank

    @staticmethod
    def scalar_multiply(A, scalar):
        """Умножение матрицы на скаляр"""
        result_data = [
            [A.data[i][j] * scalar for j in range(A.cols)]
            for i in range(A.rows)
        ]
        return Matrix(result_data)

    @staticmethod
    def is_symmetric(A):
        """Проверка, является ли матрица симметричной"""
        if A.rows != A.cols:
            return False

        for i in range(A.rows):
            for j in range(i + 1, A.cols):
                if abs(A.data[i][j] - A.data[j][i]) > 1e-10:
                    return False
        return True