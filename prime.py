# from math import isqrt

# def prime(n):
#     if n <= 2:
#         return[]

#     is_prime = [True] * n

#     is_prime[0] = False
#     is_prime[1] = False

#     for i in range(2, isqrt(n)):
#         if is_prime:
#             for x in range(i*i, n, i):
#                 is_prime[x] = False

#     return [i for i in range(n) if is_prime[i]]

# print(prime(999))
























from math import isqrt

def root(n):
    if n <= 2:
        return []

    is_prime = [True] * n
    is_prime[0] = False
    is_prime[1] = False

    for i in range(2, isqrt(n)):
        if is_prime[i]:
            for x in range(i*i, n, i):
                is_prime[x] = False


    return [i for i in range(n) if is_prime[i]]

print(root(9))