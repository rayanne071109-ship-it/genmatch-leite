-- GenMatch Leite - mesma lógica do src/recomendacao.py, em SQL.
-- Score de 0 a 100:
--   0,5 x produção da mãe normalizada (producao / 35 x 100)
-- + 0,3 x fertilidade (%)
-- + 0,2 x facilidade de parto normalizada (nota / 5 x 100)
-- + 5 pontos se a raça do touro é a mesma da vaca.
-- ROW_NUMBER() ordena os touros por vaca e o filtro
-- ranking <= 3 deixa só o top 3 por vaca.

WITH scored AS (
    SELECT
        v.id_vaca,
        v.nome AS vaca,
        v.raca AS raca_vaca,
        t.id_touro,
        t.nome AS touro,
        t.raca AS raca_touro,
        ROUND(
            0.5 * (t.producao_leite_mae_kg_dia / 35 * 100)
            + 0.3 * t.fertilidade_pct
            + 0.2 * (t.facilidade_parto_1_5 / 5 * 100)
            + CASE WHEN t.raca = v.raca THEN 5 ELSE 0 END,
            1
        ) AS score,
        t.preco_dose_reais,
        ROW_NUMBER() OVER (
            PARTITION BY v.id_vaca
            ORDER BY
                0.5 * (t.producao_leite_mae_kg_dia / 35 * 100)
                + 0.3 * t.fertilidade_pct
                + 0.2 * (t.facilidade_parto_1_5 / 5 * 100)
                + CASE WHEN t.raca = v.raca THEN 5 ELSE 0 END DESC
        ) AS ranking
    FROM vacas v
    CROSS JOIN touros t
)
SELECT
    id_vaca, vaca, raca_vaca,
    id_touro, touro, raca_touro,
    score, preco_dose_reais
FROM scored
WHERE ranking <= 3
ORDER BY id_vaca, score DESC;
