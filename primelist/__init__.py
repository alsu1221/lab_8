def prime_list(l: int, r: int) -> list:
    if not isinstance(l, int) or isinstance(l, bool):
        raise TypeError("A must be an integer")
    if not isinstance(r, int) or isinstance(r, bool):
        raise TypeError("B must be an integer")
    if l < 1:
        raise ValueError("A must be a natural number")
    if r < 1:
        raise ValueError("B must be a natural number")
    if r < l:
        raise ValueError("B must not be less than A")

    # решето Эратосфена: sieve[n] == 1, если n простое
    sieve = bytearray([1]) * (r + 1)
    sieve[0] = 0
    sieve[1] = 0
    for i in range(2, int(r**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = bytes(len(range(i * i, r + 1, i)))

    return [n for n in range(l, r + 1) if sieve[n]]
