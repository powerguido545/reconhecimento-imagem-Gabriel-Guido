# Explicação dos Erros no Código

## Erro 1: Falta de aspas na mensagem de input (Linha 6)
```python
item1 = float(input(Preço do item 1? ))
```
**Problema**: A mensagem "Preço do item 1?" está sem aspas, causando erro de sintaxe.
**Correção**: Adicionar aspas ao redor da mensagem.

---

## Erro 2: Input retornando string usado em cálculos (Linha 24-25)
```python
desconto_cupom = (input("Você tem um cupom de desconto? (Digite o percentual ou 0): "))
desconto = subtotal * (desconto_cupom / 100)
```
**Problema**: O `input()` retorna uma string. Ao tentar dividir uma string por um número (100), ocorre erro de tipo.
**Correção**: Converter o input para `float()`.

---

## Erro 3: String não formatada (Linha 34)
```python
print(" Item 2:        R$ {total_item2:.2f}")
```
**Problema**: Faltou o prefixo `f` antes das aspas, então a string não será formatada e mostrará literalmente `{total_item2:.2f}` em vez do valor.
**Correção**: Adicionar `f` antes das aspas.

---

## Erro 4: Comparação de string com número (Linha 39)
```python
if desconto_cupom > 0:
```
**Problema**: `desconto_cupom` é uma string, não pode ser comparada diretamente com um número.
**Correção**: Converter para float antes da comparação.

---

## Erro 5: Falta de indentação (Linha 40)
```python
print(f" Desconto ({desconto_cupom:.0f}%): -R$ {desconto:.2f}")
```
**Problema**: A linha está fora do bloco `if`, mas deveria estar dentro dele. Além disso, tenta formatar `desconto_cupom` que é uma string.
**Correção**: Adicionar indentação e garantir que `desconto_cupom` seja convertido para float.

---

## Resumo das Correções Necessárias
1. Linha 6: Adicionar aspas na mensagem
2. Linha 24: Converter input para float
3. Linha 25: Usar o valor convertido
4. Linha 34: Adicionar `f` antes das aspas
5. Linha 39: Converter `desconto_cupom` para float na comparação
6. Linha 40: Adicionar indentação e usar valor convertido