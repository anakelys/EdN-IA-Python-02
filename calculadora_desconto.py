nome_produto = "Camiseta"
preco_original = 50.00
porcentagem_desconto = 0.2

valor_desconto = preco_original * porcentagem_desconto
preco_final = preco_original - valor_desconto

print(f"Produto: {nome_produto}")
print(f"Preço original: R$ {preco_original:.2f}")
print(f"Desconto: R$ {valor_desconto:.2f} ({porcentagem_desconto*100:.0f}%)")
print(f"Preço final: R$ {preco_final:.2f}")