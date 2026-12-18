def __is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True


def prime_list(l: int, r: int) -> list:
    if l < 1:
        raise ValueError("A must be a natural number")
    if r < 1:
        raise ValueError("B must be a natural number")
    if r < l:
        raise ValueError("B must not be less than A")

    result = []
    for n in range(l, r + 1):
        if __is_prime(n):
            result.append(n)
    return result
