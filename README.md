# GenMatch Leite — Sistema de Recomendação de Genética Bovina

Recomendação de sêmen para inseminação artificial em pequenas propriedades leiteiras.

**O problema:** numa propriedade pequena, escolher o touro certo para cada vaca faz diferença na produção de leite, na fertilidade e na facilidade do parto. Mas a decisão costuma ser feita só na experiência, sem comparar os dados de forma organizada.

**O que este projeto faz:** compara os dados das vacas com os dados dos touros e sugere, para cada vaca, os 3 melhores sêmens, com um score transparente — dá para ver por que cada touro foi recomendado.

## Como funciona o score

O score vai de 0 a 100 e é uma média ponderada, sempre explicada:

```
score = 0,5 × produção da mãe (normalizada) 
      + 0,3 × fertilidade (%) 
      + 0,2 × facilidade de parto (normalizada)
      + 5 pontos se a raça do touro é a mesma da vaca
```

- **Produção da mãe:** produção de leite da mãe do touro, em kg/dia, normalizada para 0–100 (dividida por 35).
- **Fertilidade:** taxa de fertilidade do touro, em %.
- **Facilidade de parto:** nota de 1 a 5, normalizada para 0–100 (dividida por 5).
- **Bônus de raça:** +5 pontos quando a raça do touro é a mesma da vaca, para manter a característica do rebanho.

Nada é caixa-preta: o script mostra o score e cada componente dele.

## Tecnologias

- Python, pandas, SQL
- Pipelines de dados: CSV → limpeza → score → recomendação

## Estrutura

```
genmatch-leite/
├── README.md
├── data/
│   └── raw/
│       ├── touros.csv   # dados de exemplo dos touros
│       └── vacas.csv    # dados de exemplo das vacas
├── src/
│   └── recomendacao.py  # calcula o score e gera o top 3 por vaca
├── sql/
│   └── recomendacoes.sql  # mesma lógica, em SQL
├── run_local.py           # roda a recomendação e imprime o resultado
└── requirements.txt
```

## Como rodar

```bash
pip install -r requirements.txt
python run_local.py
```

Saída: para cada vaca, os 3 touros com maior score, com o score e os componentes.

## Dados de exemplo

Os arquivos em `data/raw/` são dados de exemplo, inventados para testar o projeto — não são dados reais de nenhuma fazenda. São 8 touros e 8 vacas, das raças Gir, Girolando e Holandês.

## Status

Em construção. Próximos passos: adicionar mais critérios ao score (por exemplo, preço da dose e histórico de saúde), e exibir as recomendações em um dashboard.

## Autora

Rayanne da Silva Rosa Fernandes — Engenheira de Dados Júnior
LinkedIn: linkedin.com/in/rayannerosacloud — GitHub: github.com/rayanne071109-ship-it
