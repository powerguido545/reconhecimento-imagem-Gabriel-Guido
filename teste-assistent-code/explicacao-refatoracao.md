# Explicação do Código refatoracao.py

## Visão Geral

Este código define uma função chamada `c(l)` que recebe uma lista de números e calcula quatro estatísticas: **total** (soma), **média**, **maior** e **menor** valor.

---

## Análise do Código

### Função `c(l)`

```python
def c(l):
    t=0
    for i in range(len(l)):
        t=t+l[i]
    m=t/len(l)
    mx=l[0]
    mn=l[0]
    for i in range(len(l)):
        if l[i]>mx:
            mx=l[i]
        if l[i]<mn:
            mn=l[i]
    return t,m,mx,mn
```

**Passo a passo:**

1. **`t=0`** - Inicializa a variável `t` (total) com zero
2. **Primeiro loop** - Percorre todos os elementos da lista e soma-os em `t`
3. **`m=t/len(l)`** - Calcula a média dividindo o total pelo número de elementos
4. **`mx=l[0]` e `mn=l[0]`** - Inicializa o maior e menor com o primeiro elemento da lista
5. **Segundo loop** - Compara cada elemento com o maior e menor atual, atualizando quando necessário
6. **`return t,m,mx,mn`** - Retorna os quatro valores calculados

### Uso da Função

```python
x=[23,7,45,2,67,12,89,34,56,11]
a,b,c2,d=c(x)
print("total:",a)
print("media:",b)
print("maior:",c2)
print("menor:",d)
```

- Cria uma lista `x` com 10 números
- Chama a função `c(x)` e desempacota os 4 resultados
- Imprime cada valor com seu rótulo

---

## Resultado da Execução

| Estatística | Valor |
|-------------|-------|
| Total       | 346   |
| Média       | 34.6  |
| Maior       | 89    |
| Menor       | 2     |

---

## Observações

- O código usa nomes de variáveis muito curtos (`c`, `l`, `t`, `m`, `mx`, `mn`), o que dificulta a leitura
- Poderia ser refatorado usando funções built-in do Python como `sum()`, `max()`, `min()` para maior clareza
- A função retorna múltiplos valores usando tuple unpacking