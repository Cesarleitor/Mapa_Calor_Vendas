# Mapa de Calor - Serra Gaúcha

Projeto desenvolvido em **Python** para criar um **mapa de calor interativo** com dados de cidades da **Serra Gaúcha**, utilizando **Pandas** para organização dos dados e **Plotly** para visualização geográfica.

## Objetivo

O objetivo deste projeto é representar, de forma visual, a quantidade de entregas em diferentes cidades da Serra Gaúcha, permitindo uma análise simples de distribuição geográfica e intensidade dos dados.

## Tecnologias utilizadas

- Python
- Pandas
- Plotly

## Estrutura do projeto

- `base_dados.py` → responsável por criar e organizar a base de dados em um DataFrame
- `Mapa_de_Calor.py` → responsável por gerar o mapa de calor interativo

## Funcionalidades

- Cadastro de cidades com latitude e longitude
- Organização dos dados em tabela com Pandas
- Geração de mapa de calor com intensidade baseada no número de entregas
- Exportação do mapa em HTML para visualização no navegador

## Exemplo de dados utilizados

As informações da base incluem:

- Cidade
- Estado
- Latitude
- Longitude
- Quantidade de entregas

## Como executar o projeto

1. Clone este repositório:
```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
