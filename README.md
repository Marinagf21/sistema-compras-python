# Sistema de Compras em Python

Programa simples que verifica se o usuário possui saldo suficiente para realizar uma compra.

## Como funciona

O programa pede dois valores:

valor -> saldo do usuário  
valor_compras -> valor da compra  

Se o saldo for menor que o valor da compra, o programa informa que o saldo é insuficiente.

Caso contrário, ele mostra o saldo restante após a compra.

## Código

valor= int(input())
valor_compras= int(input())
if valor<valor_compras:
  print("seu saldo é insuficiente para essa compra")
else:
  saldo= valor-valor_compras
  print(saldo)
