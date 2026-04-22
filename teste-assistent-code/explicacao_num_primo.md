# Explicação Técnica - Verificação de Números Primos

## Visão Geral

Este código implementa um módulo para verificação de números primos em Python, seguindo princípios de **Clean Code**.

## Princípios Clean Code Aplicados

### 1. Nomes Significativos

| Antes | Depois | Justificativa |
|-------|--------|---------------|
| `eh_primo(n)` | `is_prime(number)` | Nome em inglês (padrão), mais descritivo |
| `n` | `number` | Parâmetro com nome claro |
| `i` | `divisor` | Nome que indica propósito |

### 2. Docstrings Completas

O código agora inclui:
- Descrição da função
- Parâmetros com tipos
- Retorno com tipo
- Possíveis exceções
- Exemplos de uso (doctest)

### 3. Tratamento de Erros

```python
if number < 0:
    raise ValueError("Número negativo fornecido")
```

Adiciona validação com exceção significativa.

### 4. Funções Pequenas e Coesas

- `is_prime()`: Verifica se um número é primo
- `get_primes_up_to()`: Retorna lista de primos até um limite

## Análise do Código

### Função `is_prime(number)`

```python
def is_prime(number: int) -> bool:
```

#### Tipos Annotations

- `number: int` → Parâmetro inteiro
- `bool` → Retorno booleano

#### Estrutura e Lógica

| Linha | Condição | Propósito |
|-------|----------|-----------|
| `number < 0` | Levanta `ValueError` | Tratamento de erro |
| `number < 2` | Retorna `False` | 0 e 1 não são primos |
| `number == 2` | Retorna `True` | Único primo par |
| `number % 2 == 0` | Retorna `False` | Elimina pares |

#### Otimização Principal

```python
limit = isqrt(number)

for divisor in range(3, limit + 1, 2):
    if number % divisor == 0:
        return False
```

- **`isqrt(number)`**: Função otimizada para raiz quadrada inteira (Python 3.8+)
- **`range(3, limit + 1, 2)`**: Apenas números ímpares

#### Complexidade

| Métrica | Valor | Explicação |
|---------|-------|------------|
| Tempo | O(√n) | Loop executa até √n no pior caso |
| Espaço | O(1) | Usa apenas variáveis de tamanho fixo |

### Função `get_primes_up_to(limit)`

```python
def get_primes_up_to(limit: int) -> list[int]:
    return [n for n in range(2, limit + 1) if is_prime(n)]
```

Usa **list comprehension** para código mais conciso e idiomático.

### Bloco de Testes

```python
if __name__ == "__main__":
    test_cases = [1, 2, 3, 4, 5, 17, 18, 19, 20, 97]
    
    print("Teste da função is_prime:")
    print("-" * 30)
    
    for num in test_cases:
        status = "primo" if is_prime(num) else "não primo"
        print(f"{num:>3} → {status}")
```

Melhorias:
- Variável renomeada para `test_cases`
- Formatação com `f"{num:>3}"` para alinhamento
- Separadores visuais

## Casos de Teste

| Entrada | Saída | Motivo |
|---------|-------|--------|
| 1 | `False` | Não é primo por definição |
| 2 | `True` | Único primo par |
| 3 | `True` | Primo |
| 4 | `False` | Divisível por 2 |
| 17 | `True` | Primo |
| 97 | `True` | Primo |

## Comparação: Antes vs Depois

| Aspecto | Antes | Depois |
|---------|-------|--------|
| Nome da função | `eh_primo` | `is_prime` |
| Tipos | Não | Sim (annotations) |
| Docstring | Básica | Completa com exemplos |
| Tratamento de erros | Não | Sim (ValueError) |
| Módulo | Não | Sim (docstring) |
| Funções extras | Não | Sim (`get_primes_up_to`) |
| Formatação saída | Simples | Alinhada |

## Possíveis Melhorias Futuras

1. **Cache**: Usar `@lru_cache` para memorizar resultados
2. **Crivo de Eratóstenes**: Para listar muitos primos
3. **Testes unitários**: Usar `unittest` ou `pytest`
4. **Type hints completos**: Adicionar `from __future__ import annotations`
3. **Números grandes**: Para primos muito grandes, usar bibliotecas como `sympy`