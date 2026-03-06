valor= int(input())
valor_compras= int(input())
if valor<valor_compras:
  print("seu saldo é insuficiente para essa compra")
else:
  saldo= valor-valor_compras
  print(saldo)
