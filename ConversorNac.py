import re

texto = """
2009/03/02, 16:45:31,"Lasair III","LasairI||_350L",80134,"'.,"7689",0,1,1,1,00:00 :05, CM, 0.004166484,2 0.5 56687 5.0 90.0 Analog 1","mA", NaN, NaN, NaN,"Analog 2", mA
"NaN, NaN, NaN,"Analog 3",'mA",NaN, NaN, NaN, "Analog 4",'mA",NaN, NaN,NaN,"n/a",'n/a
"NaN, NaN, NaN,"n/a","n/a", NaN, NaN, NaN
"""


texto = texto.replace("\n", " ")  # remove quebra de linha
texto = texto.split("Analog 1")[0] + "Analog 1"  # corta tudo após Analog 1

# --------data e hora---------

padrao_data = r'(\d{4}/\d{2}/\d{2}),\s*(\d{2}:\d{2}:\d{2})'
resultado_data = re.search(padrao_data, texto)

# --------sala-------

padrao_sala = r'"(\d+)",0,1,1,1'
resultado_sala = re.search(padrao_sala, texto)

# --------particulas----------

padrao_particulas = r'0\.5\s+(\d+)\s+5\.0\s+([\d]+(?:,\d+)?)'
resultado_particulas = re.search(padrao_particulas, texto)


if resultado_data and resultado_sala and resultado_particulas:

    data = resultado_data.group(1)
    hora = resultado_data.group(2)

    sala = int(resultado_sala.group(1))

    particula_05 = int(resultado_particulas.group(1))
    particula_50 = float(
        resultado_particulas.group(2).replace(',', '.')
    )

    print("Data:", data)
    print("Hora:", hora)
    print("Sala:", sala)
    print("Partículas 0.5:", particula_05)
    print("Partículas 5.0:", particula_50)

else:
    print("Valor não encontrado!")



