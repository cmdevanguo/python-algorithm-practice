def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True

def goldbach(even):
    for a in range(2, even // 2 + 1):
        if is_prime(a) and is_prime(even - a):
            return a, even - a

def main():
    n = int(input())
    for even in range(4, n + 1, 2):
        a, b = goldbach(even)
        print(f"{even}={a}+{b}")

main()