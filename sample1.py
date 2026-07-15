n = int(input("Enter the value of N:"))
for i in range(n, 0, -1):
    print('*' *i)
for i in range(2, n + 1):
    print('*' * i)



n = int(input("Enter the value of N:"))
for i in range(n):
    for j in range(n):
        if i == 0 or i == n - 1 or j == 0 or j == n - 1:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()


n = int(input("Enter the value of M:"))
for i in range(1, n + 1):
    print('*' * i)
