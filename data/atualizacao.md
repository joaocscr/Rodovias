# Atualização dos dados — 07/12/2026

Gerado por `python scripts/atualizar.py` (sem --baixar, --dominios debentures). Diferenças em relação à versão de `data/intel/` no último commit do git.

## Precisa de você

- **Debêntures — telas e negócios das corretoras (XP e BTG)** — tela de 07/12/2026; negócios e intenções até 04/12/2026 (3 dias atrás). Exporte as telas de debêntures isentas da XP e da BTG (do dia) e os negócios (BTG) e intenções (XP) desde 04/12/2026 e mande na conversa ou salve na pasta Rodovias do Google Drive.
- **IDEX-Infra (IDEX Analytics)** — planilha de dados até 04/12/2026 (3 dias atrás); relatório mensal até 10/2026. Salve na pasta Rodovias do Google Drive a planilha de dados mais recente do IDEX-Infra Geral (datafile .xlsx) e o último relatório mensal em PDF.
- **claude/fervent-brahmagupta-im7fop** — 1 commit(s) fora do main. Junte ao branch desta atualização (git merge) antes de gerar os blocos: históricos versionados (data/indices/) podem ter dias que as fontes já tiraram do ar. Depois, o merge no main é do usuário.

## Não atualizou nesta rodada

Nada: todos os domínios pedidos rodaram.

## Novidades nas fontes (pedem ajuste no código)

Nenhuma.

## Passos

| Passo | Resultado | Detalhe |
|---|---|---|
| debentures | ok |  |
| fontes_bloco | ok |  |
| validação da verificação | ok |  |
| build.py (HTML) | ok |  |

## O que mudou por bloco

Registros: itens das coleções principais de cada bloco (valores preenchidos); KB: JSON compacto, como entra no HTML.

| Bloco | Registros antes | Registros depois | KB antes | KB depois | Mudou |
|---|---:|---:|---:|---:|---|
| agro | 5.571 | 5.571 | 210,6 | 210,6 | não |
| antt | 2.116 | 2.116 | 428,1 | 428,1 | não |
| carga | 4.312 | 4.312 | 141,3 | 141,3 | não |
| debentures | 262 | 271 | 128,1 | 137,4 | sim (+9,3 KB) |
| estaduais | 16.238 | 16.238 | 2.949,8 | 2.949,8 | não |
| fontes | 57 | 57 | 31,5 | 31,5 | não |
| ida | 104 | 104 | 14,9 | 14,9 | não |
| idex | 144 | 144 | 12,2 | 12,2 | não |
| multimodal | 3.207 | 3.207 | 414,8 | 414,8 | não |
| municipios | 5.571 | 5.571 | 1.687,6 | 1.687,6 | não |
| pipeline | 64 | 64 | 45,4 | 45,4 | não |
| rotas | 232 | 232 | 157,8 | 157,8 | não |
| trafego | 11.963 | 11.963 | 132,4 | 132,4 | não |
| vmda2025 | 14.923 | 14.923 | 229,3 | 229,3 | não |

## Curadoria manual

21 itens. Cada um diz o arquivo a editar; depois rode de novo o comando.

### Itens do pipeline sem fonte oficial (6)

- **BA - PPP rodoviária estadual (~1.000 km, FDIRS/PPI; inclui piloto Oeste ~700 km) (ba-ppp-fdirs)** — fonte só de imprensa (verificado = false): procure página ou documento oficial e atualize fonte_url e verificado em data/intel/pipeline.csv
- **MG Lote 9 - Zona da Mata (mg-lote9-zona-da-mata)** — fonte só de imprensa (verificado = false): procure página ou documento oficial e atualize fonte_url e verificado em data/intel/pipeline.csv
- **SE - Piloto PPI de concessão simplificada (~300 km, PPP administrativa sem pedágio) (se-piloto-ppi)** — fonte só de imprensa (verificado = false): procure página ou documento oficial e atualize fonte_url e verificado em data/intel/pipeline.csv
- **SP - Lote Centro-Oeste Paulista (sp-centro-oeste)** — fonte só de imprensa (verificado = false): procure página ou documento oficial e atualize fonte_url e verificado em data/intel/pipeline.csv
- **SP - Lote Litoral Norte (sp-litoral-norte)** — fonte só de imprensa (verificado = false): procure página ou documento oficial e atualize fonte_url e verificado em data/intel/pipeline.csv
- **SP - Rota Verde (sp-rota-verde)** — fonte só de imprensa (verificado = false): procure página ou documento oficial e atualize fonte_url e verificado em data/intel/pipeline.csv

### Consórcios vencedores sem composição na base de consórcios (1)

- **Consórcio Acciona (Rodovia do Aço, 2007)** — vencedor sem composição localizada: pesquise os integrantes (ata do leilão, ato de homologação, concessionária) e preencha data/roadshow/consorcios.json

### Consórcios que a ata do leilão não lista (1)

- **Consórcio Via dos Sertões (BR-116/PR/SP - Otimização Régis Bittencourt, 2026)** — o nome está na lista de proponentes do leilão, mas a ata oficial não o traz (provável erro de entrada): confira a fonte e corrija o proponente em data/roadshow/mercado.json, ou tire a marca fora_da_ata de data/roadshow/consorcios.json

### Debêntures sem série pública ou sem curva das NTN-B (indicador ou spread "—") (2)

- **Curva das NTN-B (taxa indicativa da ANBIMA)** — sem arquivo da ANBIMA em 15/10/2026, 30/10/2026, 03/11/2026, 04/11/2026, 05/11/2026, 06/11/2026, 17/11/2026, 18/11/2026, 19/11/2026, 23/11/2026, 24/11/2026, 25/11/2026, 26/11/2026, 07/12/2026 (feriado ou dia ainda não publicado): o spread dos negócios e intenções desses dias fica "—"; rode `python scripts/atualizar.py --baixar --dominios debentures` quando a ANBIMA publicar
- **Curva das NTN-B, dias anteriores ao primeiro arquivo (sem ação)** — sem arquivo da ANBIMA em 01/10/2026, 02/10/2026, 05/10/2026, 06/10/2026, 07/10/2026, 08/10/2026, 09/10/2026, 13/10/2026: são anteriores a 14/10/2026, o primeiro dia com curva, e o site da ANBIMA só guarda os arquivos recentes, então não voltam a ser publicados; o spread desses dias fica "—" de forma permanente e não há o que baixar

### Taxas de debêntures fora do intervalo plausível (fora das médias) (11)

- **COMT11 (negócios BTG)** — taxa de 60,00% (IPCA+) em 2 linha(s) da planilha, provável erro de digitação: ficou fora da taxa média e do spread, mas conta no volume e no número; confira com a corretora e, se for o caso, corrija a planilha em data/raw/debentures/ e rode de novo
- **ENTV12 (negócios BTG)** — taxa de 65,00% (IPCA+) em 3 linha(s) da planilha, provável erro de digitação: ficou fora da taxa média e do spread, mas conta no volume e no número; confira com a corretora e, se for o caso, corrija a planilha em data/raw/debentures/ e rode de novo
- **ENTV13 (negócios BTG)** — taxa de 125,00% (IPCA+) em 1 linha(s) da planilha, provável erro de digitação: ficou fora da taxa média e do spread, mas conta no volume e no número; confira com a corretora e, se for o caso, corrija a planilha em data/raw/debentures/ e rode de novo
- **ENTV13 (negócios BTG)** — taxa de 130,00% (IPCA+) em 1 linha(s) da planilha, provável erro de digitação: ficou fora da taxa média e do spread, mas conta no volume e no número; confira com a corretora e, se for o caso, corrija a planilha em data/raw/debentures/ e rode de novo
- **HARG11 (negócios BTG)** — taxa de 110,00% (IPCA+) em 2 linha(s) da planilha, provável erro de digitação: ficou fora da taxa média e do spread, mas conta no volume e no número; confira com a corretora e, se for o caso, corrija a planilha em data/raw/debentures/ e rode de novo
- **IVIAA0 (intenções XP)** — taxa de 910,06% (IPCA+) em 1 linha(s) da planilha, provável erro de digitação: ficou fora da taxa média e do spread, mas conta no volume e no número; confira com a corretora e, se for o caso, corrija a planilha em data/raw/debentures/ e rode de novo
- **MGPRA0 (negócios BTG)** — taxa de 140,00% (IPCA+) em 1 linha(s) da planilha, provável erro de digitação: ficou fora da taxa média e do spread, mas conta no volume e no número; confira com a corretora e, se for o caso, corrija a planilha em data/raw/debentures/ e rode de novo
- **MGPRA0 (negócios BTG)** — taxa de 160,00% (IPCA+) em 2 linha(s) da planilha, provável erro de digitação: ficou fora da taxa média e do spread, mas conta no volume e no número; confira com a corretora e, se for o caso, corrija a planilha em data/raw/debentures/ e rode de novo
- **MGPRA0 (negócios BTG)** — taxa de 190,00% (IPCA+) em 1 linha(s) da planilha, provável erro de digitação: ficou fora da taxa média e do spread, mas conta no volume e no número; confira com a corretora e, se for o caso, corrija a planilha em data/raw/debentures/ e rode de novo
- **STBP35 (negócios BTG)** — taxa de 75,00% (IPCA+) em 1 linha(s) da planilha, provável erro de digitação: ficou fora da taxa média e do spread, mas conta no volume e no número; confira com a corretora e, se for o caso, corrija a planilha em data/raw/debentures/ e rode de novo
- **VBRR11 (intenções XP)** — taxa de 1.067,00% (IPCA+) em 1 linha(s) da planilha, provável erro de digitação: ficou fora da taxa média e do spread, mas conta no volume e no número; confira com a corretora e, se for o caso, corrija a planilha em data/raw/debentures/ e rode de novo
