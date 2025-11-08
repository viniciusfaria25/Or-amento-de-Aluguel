import csv

print("=== Sistema de Orçamento de Aluguel - Imobiliária R.M ===\n")

# Tipos de imóveis e valores base
valores_base = {
    "apartamento": 700.00,
    "casa": 900.00,
    "estudio": 1200.00
}

# Contrato
valor_contrato = 2000.00

# Entrada do tipo de imóvel
tipo = input("Tipo de imóvel (apartamento / casa / estudio): ").strip().lower()

if tipo not in valores_base:
    print("Tipo inválido! Encerrando o programa.")
    exit()

valor_mensal = valores_base[tipo]

# Quartos (exceto estúdio)
if tipo != "estudio":
    quartos = int(input("Quantidade de quartos (1 ou 2): "))
    if tipo == "apartamento" and quartos == 2:
        valor_mensal += 200
    elif tipo == "casa" and quartos == 2:
        valor_mensal += 250
else:
    quartos = 1

# Vagas de garagem / estacionamento
if tipo in ["apartamento", "casa"]:
    garagem = input("Deseja incluir vaga de garagem? (s/n): ").strip().lower()
    if garagem == "s":
        valor_mensal += 300
elif tipo == "estudio":
    vagas = int(input("Quantas vagas de estacionamento? (0, 2 ou mais): "))
    if vagas == 2:
        valor_mensal += 250
    elif vagas > 2:
        valor_mensal += 250 + (vagas - 2) * 60

# Desconto (apartamento sem crianças)
if tipo == "apartamento":
    criancas = input("Possui crianças? (s/n): ").strip().lower()
    if criancas == "n":
        valor_mensal *= 0.95  # desconto de 5%

# Valor do contrato parcelado
parcelas = int(input("Em quantas vezes deseja parcelar o contrato? (1 a 5): "))
if parcelas < 1 or parcelas > 5:
    parcelas = 5

valor_parcela = valor_contrato / parcelas

# Resultado final
print("\n=== ORÇAMENTO GERADO ===")
print(f"Tipo de imóvel: {tipo.capitalize()}")
print(f"Quartos: {quartos}")
print(f"Valor mensal do aluguel: R$ {valor_mensal:.2f}")
print(f"Contrato: R$ {valor_contrato:.2f} ({parcelas}x de R$ {valor_parcela:.2f})")

# Gerar CSV com 12 parcelas do aluguel
with open("orcamento_12_meses.csv", "w", newline="") as arquivo_csv:
    escritor = csv.writer(arquivo_csv)
    escritor.writerow(["Mês", "Valor do Aluguel", "Parcela do Contrato", "Total"])
    for mes in range(1, 13):
        total_mes = valor_mensal + valor_parcela
        escritor.writerow([mes, f"R$ {valor_mensal:.2f}", f"R$ {valor_parcela:.2f}", f"R$ {total_mes:.2f}"])

print("\nArquivo 'orcamento_12_meses.csv' gerado com sucesso!")
