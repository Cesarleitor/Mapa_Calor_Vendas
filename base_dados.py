#  CRIAR DADOS

import pandas as pd


# Cidades
Cidade = ['Caxias do Sul', 'Bento Gonçalves', 'Gramado', 'Canela',
           'Farroupilha', 'Garibalde', 'Nova Petrópolis', 'Carlos Barbosa',
           'Flores da Cunha', 'São Francisco de Paula']

Estado = [ 'Rio Grande do Sul', 'Rio Grande do Sul', 'Rio Grande do Sul', 'Rio Grande do Sul', 'Rio Grande do Sul',
           'Rio Grande do Sul', 'Rio Grande do Sul', 'Rio Grande do Sul', 'Rio Grande do Sul', 'Rio Grande do Sul']

Latitude = [-29.1678, -29.1645, -29.3747, -29.3653, -29.2250, -29.2566, -29.3764, -29.2974, -29.0289, -29.4489]

Longitude = [-51.1794, -51.5163, -50.8764, -50.8153, -51.3478, -51.5335, -51.1143, -51.5036, -51.1817, -50.5836]

Entregas = [1000, 1200, 900, 500, 700, 900, 2500, 4000, 590, 1350]

# DICIONÁRIO

Dicionario = {
    'Cidade': Cidade,
    'UF': Estado,
    'Lat': Latitude,
    'Log': Longitude,
    'Entregas': Entregas
}


Base_Dados = pd.DataFrame ( Dicionario)

print(Base_Dados)

