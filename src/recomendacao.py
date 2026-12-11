"""GenMatch Leite - recomendação de sêmen por vaca.

Lê data/raw/touros.csv e data/raw/vacas.csv, calcula um score
transparente de 0 a 100 para cada par vaca x touro e devolve
o top 3 de touros para cada vaca.

Score:
    0,5 x produção da mãe normalizada (producao / 35 x 100)
  + 0,3 x fertilidade (%)
  + 0,2 x facilidade de parto normalizada (nota / 5 x 100)
  + 5 pontos se a raça do touro é a mesma da vaca
"""
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent.parent
TOUROS = BASE / "data" / "raw" / "touros.csv"
VACAS = BASE / "data" / "raw" / "vacas.csv"


def calcular_score(touro, vaca):
    producao_norm = touro["producao_leite_mae_kg_dia"] / 35 * 100
    fertilidade = touro["fertilidade_pct"]
    parto_norm = touro["facilidade_parto_1_5"] / 5 * 100
    bonus_raca = 5 if touro["raca"] == vaca["raca"] else 0
    score = 0.5 * producao_norm + 0.3 * fertilidade + 0.2 * parto_norm + bonus_raca
    return round(score, 1), round(producao_norm, 1), round(parto_norm, 1), bonus_raca


def recomendar(touros, vacas, top_n=3):
    linhas = []
    for _, vaca in vacas.iterrows():
        for _, touro in touros.iterrows():
            score, prod_norm, parto_norm, bonus = calcular_score(touro, vaca)
            linhas.append(
                {
                    "id_vaca": vaca["id_vaca"],
                    "vaca": vaca["nome"],
                    "raca_vaca": vaca["raca"],
                    "id_touro": touro["id_touro"],
                    "touro": touro["nome"],
                    "raca_touro": touro["raca"],
                    "score": score,
                    "producao_norm": prod_norm,
                    "fertilidade_pct": touro["fertilidade_pct"],
                    "parto_norm": parto_norm,
                    "bonus_raca": bonus,
                    "preco_dose_reais": touro["preco_dose_reais"],
                }
            )
    ranking = pd.DataFrame(linhas)
    ranking = ranking.sort_values(["id_vaca", "score"], ascending=[True, False])
    return ranking.groupby("id_vaca").head(top_n).reset_index(drop=True)


def main():
    touros = pd.read_csv(TOUROS)
    vacas = pd.read_csv(VACAS)
    top3 = recomendar(touros, vacas)
    for id_vaca, grupo in top3.groupby("id_vaca"):
        vaca = grupo.iloc[0]
        print(f"\nVaca {vaca['vaca']} ({id_vaca}, {vaca['raca_vaca']}):")
        for i, (_, linha) in enumerate(grupo.iterrows(), start=1):
            print(
                f"  {i}. {linha['touro']} ({linha['raca_touro']}) "
                f"- score {linha['score']} "
                f"(produção {linha['producao_norm']}, "
                f"fertilidade {linha['fertilidade_pct']}, "
                f"parto {linha['parto_norm']}, "
                f"bônus raça +{linha['bonus_raca']}) "
                f"- R$ {linha['preco_dose_reais']:.2f}/dose"
            )
    return top3


if __name__ == "__main__":
    main()
