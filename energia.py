potencia = int(input("potência do aparelho: "))
horas = int(input("Digite as horas de uso por dia: "))
dias = int(input("Dias de uso por mês: "))

operação = potencia * horas / 1000
mensal = operação * dias
custoMensal = mensal * 5

print(f"Consumo por dia = {operação}Kwh")
print(f"Consumo por mês = {mensal}")
print(f"Custo por mês = R${custoMensal}")