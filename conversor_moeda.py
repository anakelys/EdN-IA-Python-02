valor_reais = 100.00
taxa_dolar = 5.60
taxa_euro = 6.60

conversao_dolar = valor_reais / taxa_dolar
conversao_euro = valor_reais / taxa_euro

print(f"R$ {valor_reais:.2f} equivalem a US$ {conversao_dolar:.2f}")
print(f"R$ {valor_reais:.2f} equivalem a € {conversao_euro:.2f}")
