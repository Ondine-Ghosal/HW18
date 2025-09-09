def find_paths(path, i, j, n, m):
    if i == n - 1 and j == m - 1:
        print(path)
        return
    if i < n - 1:
        find_paths(path + 'd', i + 1, j, n, m)
    if j < m - 1:
        find_paths(path + 'r', i, j + 1, n, m)

n = int(input("Enter number of rows: "))
m = int(input("Enter number of columns: "))
find_paths('', 0, 0, n, m)
