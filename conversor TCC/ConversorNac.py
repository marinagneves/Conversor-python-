import re

texto = input("Cole o texto aqui:\n")

# remove quebra de linha
texto = texto.replace("\n", " ")

# PEGA SOMENTE A PARTE ÚTIL
texto = texto.split('Analog 1')[0] + 'Analog 1",'


padrao_data = r'(\d{4}/\d{2}/\d{2}),\s*(\d{2}:\d{2}:\d{2})'

resultado_data = re.search(padrao_data, texto)



id_particula = r'0\.5\s+(\d+)\s+5\.0\s+([\d]+(?:,\d+)?)\s+Analog\s*1'

resultado_particula = re.search(id_particula, texto)


if resultado_data and resultado_particula:

    data = resultado_data.group(1)
    hora = resultado_data.group(2)

    sala = int(resultado_particula.group(1))

    particula = float(
        resultado_particula.group(2).replace(',', '.')
    )

    print("Data:", data)
    print("Hora:", hora)
    print("Sala:", sala)
    print("Partículas:", particula)

else:
    print("Valor não encontrado!")



