"""Módulo para verificação de números primos."""

from math import isqrt


def is_prime(number: int) -> bool:
    """Verifica se um número é primo.
    
    Args:
        number: Número inteiro positivo a ser verificado.
    
    Returns:
        True se o número for primo, False caso contrário.
    
    Raises:
        ValueError: Se o número for negativo.
    
    Examples:
        >>> is_prime(2)
        True
        >>> is_prime(4)
        False
        >>> is_prime(17)
        True
    """
    if number < 0:
        raise ValueError("Número negativo fornecido")
    
    if number < 2:
        return False
    
    if number == 2:
        return True
    
    if number % 2 == 0:
        return False
    
    limit = isqrt(number)
    
    for divisor in range(3, limit + 1, 2):
        if number % divisor == 0:
            return False
    
    return True


def get_primes_up_to(limit: int) -> list[int]:
    """Retorna todos os números primos até o limite especificado.
    
    Args:
        limit: Limite superior (inclusivo).
    
    Returns:
        Lista de números primos até o limite.
    """
    return [n for n in range(2, limit + 1) if is_prime(n)]


# Testes
if __name__ == "__main__":
    test_cases = [1, 2, 3, 4, 5, 17, 18, 19, 20, 97]
    
    print("Teste da função is_prime:")
    print("-" * 30)
    
    for num in test_cases:
        status = "primo" if is_prime(num) else "não primo"
        print(f"{num:>3} → {status}")
    
    print("-" * 30)
    print(f"Primos até 50: {get_primes_up_to(50)}")