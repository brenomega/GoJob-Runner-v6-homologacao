# Contrato de `normalize(s)`

`normalize(s)` recebe uma string e retorna uma string. Remove todos os espaços
do início e do fim da entrada e converte as letras para minúsculas. Os espaços
internos são preservados, inclusive quando há vários espaços consecutivos.

A entrada vazia (`""`) retorna `""`. Uma entrada composta apenas por espaços
também retorna `""`. O contrato cobre apenas entradas do tipo string.

## Exemplos

```text
normalize("  OlÁ  MUNDO  ") → "olá  mundo"
normalize("SEM BORDAS") → "sem bordas"
normalize("já normalizado") → "já normalizado"
normalize("   ") → ""
normalize("") → ""
```
