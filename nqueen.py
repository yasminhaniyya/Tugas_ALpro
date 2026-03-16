import time

N = 4  # ukuran papan

board = [[0 for _ in range(N)] for _ in range(N)]

def print_board():
    for row in board:
        print(" ".join("Q" if x == 1 else "." for x in row))
    print("\n")
    time.sleep(0.5)

def is_safe(row, col):
    
    # cek kiri
    for i in range(col):
        if board[row][i] == 1:
            return False

    # cek diagonal kiri atas
    i, j = row, col
    while i >= 0 and j >= 0:
        if board[i][j] == 1:
            return False
        i -= 1
        j -= 1

    # cek diagonal kiri bawah
    i, j = row, col
    while i < N and j >= 0:
        if board[i][j] == 1:
            return False
        i += 1
        j -= 1

    return True


def solve(col):

    if col >= N:
        return True

    for i in range(N):

        if is_safe(i, col):

            board[i][col] = 1
            print(f"Letakkan Queen di ({i},{col})")
            print_board()

            if solve(col + 1):
                return True

            board[i][col] = 0
            print(f"Backtrack dari ({i},{col})")
            print_board()

    return False


if solve(0):
    print("Solusi ditemukan:")
    print_board()
else:
    print("Tidak ada solusi")