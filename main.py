import random



print("Bem-vindo ao sistema de transferência bancária!")
quantidade_total = float(input("quantidade total a ser transferida:  "))
quantidade_transferida = 0.0
transferencias = []
digitos = []
digitos_contagem = []

while quantidade_transferida < quantidade_total:


    valor_transferencia = 10 ** random.uniform(1, 4)  # Gerar um valor de transferência aleatório entre 0.01 e 10.000

    if valor_transferencia + quantidade_transferida < quantidade_total:
        transferencias.append(valor_transferencia)
        digitos.append(int(str(valor_transferencia)[0]))
        quantidade_transferida = sum(transferencias)
        quantidade_de_transferencia = len(transferencias)

    else:
        valor_transferencia = quantidade_total - quantidade_transferida
        transferencias.append(valor_transferencia)
        digitos.append(int(str(valor_transferencia)[0]))
        quantidade_transferida = sum(transferencias)
        quantidade_de_transferencia = len(transferencias)

    print(f"Transferências realizadas: {quantidade_de_transferencia}")
    print(f"Valor da transferência atual: {valor_transferencia:.2f}")
    print(f"Valor total transferido até agora: {quantidade_transferida:.2f}")

for d in range(1, 10):
    contagem = digitos.count(d)
    digitos_contagem.append([d, contagem])


print("Detalhes das transferências:")
for i, valor in enumerate(transferencias, start=1):
    print(f"Transferência {i}: R$ {valor:.2f}")

print("----------------------------------------------------------------")
print("Transferência concluída com sucesso!")
print(f"Total de transferências realizadas: {quantidade_de_transferencia}")
print(f"Valor total transferido: {quantidade_transferida:.2f}")
print("----------------------------------------------------------------")

print(f'Contagem dos dígitos iniciais das transferências: {digitos_contagem}')
print("Distribuição dos dígitos iniciais:")
for digito, contagem in digitos_contagem:
    percentual = (contagem / quantidade_de_transferencia) * 100
    barra = "█" * int(percentual / 2)
    print(f"  Dígito {digito}: {barra} {percentual:.1f}%")




    