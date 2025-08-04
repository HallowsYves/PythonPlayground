def matrixMaker(row: int, cols: int, value: int):
    """
    Generates a matrix based on given parameters

    Args:
        row (int): number of rows to create
        cols (int): number of cols to create
        value (int): Value to put inside the matrix

    Returns:
        2D Array: returns created matrix
    """
    matrix = []
    for x in range(row):
        col = [value for _ in range(cols)]
        matrix.append(col)
    
    for row in matrix:
        print(row)
    return matrix