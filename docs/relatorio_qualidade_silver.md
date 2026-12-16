# Relatório de qualidade da Silver

## Conferência por tabela

| tabela | entrada | chave_nula | duplicatas | fora_dominio | saida | marcador_nulo | falhas_de_tipo | balanceia |
|---|---|---|---|---|---|---|---|---|
| matches | 184069 | 0 | 0 | 0 | 184069 | 0 | 0 | True |
| teamstats | 368138 | 0 | 0 | 0 | 368138 | 0 | 0 | True |
| teambans | 1099185 | 0 | 0 | 0 | 1099185 | 0 | 0 | True |
| champs | 138 | 0 | 0 | 0 | 138 | 0 | 0 | True |
| stats | 1834517 | 0 | 0 | 0 | 1834517 | 415340 | 0 | True |
| participants | 1834520 | 0 | 0 | 0 | 1834520 | 0 | 0 | True |

## Marcadores e reconciliação

| tabela | quantidade |
|---|---|
| participants sem stats | 3 |
| participants sem partida | 0 |
| participants com campeão desconhecido | 0 |
| participants em partidas 3v3 | 9228 |
| partidas incompletas (fora do team_win) | 3 |
| teambans com campeão desconhecido | 0 |
| teambans sem partida | 0 |
| teamstats sem partida | 0 |
| linhas do team_win | 368132 |
