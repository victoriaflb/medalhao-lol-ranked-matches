# ⚔️ Medalhão LoL Ranked Matches

<p align="center">
  <img src="https://giffiles.alphacoders.com/526/52696.gif" width="700">
</p>

<p align="center">
  <strong>Data Engineering • Apache Spark • MinIO • Data Lake</strong>
</p>

## Sobre o projeto

O **Medalhão LoL Ranked Matches** é um projeto de Engenharia de Dados voltado à construção de um pipeline para processamento e armazenamento de dados de partidas ranqueadas (*Ranked Matches*) do League of Legends, seguindo a arquitetura Medalhão (Bronze, Silver e Gold).

A proposta é explorar tecnologias utilizadas em arquiteturas modernas de dados, desenvolvendo um ambiente de processamento distribuído com Apache Spark e armazenamento de objetos com MinIO.

Este é o projeto final da disciplina de Engenharia de Dados (prof. Wuldson Franco). O projeto está em desenvolvimento.

## Objetivos

- Estruturar um ambiente de Engenharia de Dados utilizando Docker.
- Configurar o Apache Spark para processamento de dados.
- Utilizar o MinIO como armazenamento de objetos compatível com S3.
- Desenvolver processos de ingestão e transformação de dados.
- Implementar as camadas Bronze, Silver e Gold.
- Garantir qualidade dos dados com testes antes da publicação na Gold.
- Responder a perguntas de negócio a partir das tabelas Gold.
- Explorar ferramentas do ecossistema Python para análise e manipulação de dados.

## Fonte dos dados e licença

- **Base:** [League of Legends Ranked Matches](https://www.kaggle.com/datasets/paololol/league-of-legends-ranked-matches), de Paolo Campanelli, publicada no Kaggle.
- **Origem dos dados:** Riot Games. Os dados estão sujeitos às políticas de dados da Riot.
- **Licença no Kaggle:** "Other" (não é uma licença aberta como CC BY).
- **Os CSVs não estão neste repositório.** Pela licença, o repositório versiona apenas o código. Para obter os dados, veja "Como executar".
- **Dados pessoais:** a base não tem nome de jogador nem ID de conta (apenas campeão, posição, feitiços e estatísticas da partida).
- **Período dos dados:** as partidas são de **maio de 2014 a junho de 2017** (patches 4.x a 7.x), ou seja, **não são dados atuais**. A tabela `champs` tem 138 campeões, enquanto o jogo hoje tem 173; o jogo também mudou em itens, mapa e balanceamento. Os resultados deste projeto descrevem aquele período, não o jogo de hoje.

### Tabelas (landing e Bronze)

| Tabela | Linhas | Descrição |
|---|---:|---|
| `matches` | 184.069 | Uma linha por partida (`id`, `gameid`, `queueid`, `seasonid`, `duration`, `creation`, `version`) |
| `participants` | 1.834.520 | Uma linha por jogador em cada partida (`id`, `matchid`, `player`, `championid`, `role`, `position`) |
| `stats1` | 999.999 | Estatísticas do jogador na partida (`id` liga com `participants.id`) |
| `stats2` | 834.518 | Mesmo esquema de `stats1`, será unida a ela na Silver |
| `teamstats` | 368.138 | Uma linha por partida e time (primeiros objetivos e contagens) |
| `teambans` | 1.099.185 | Campeões banidos por partida e time |
| `champs` | 138 | Nomes dos campeões |

Volume total: cerca de 712 MB em CSV. A coluna de data é `matches.creation` (milissegundos desde 1970).

## Perguntas de negócio

1. **O lado azul ou o vermelho vence mais, e isso muda por temporada ou patch?**
   Tabela Gold: `gold_winrate_por_lado`, uma linha por lado × temporada × patch.
2. **Quais campeões têm maior taxa de vitória e de banimento, por patch e posição?**
   Tabela Gold: `gold_campeao_por_patch`, uma linha por campeão × patch × posição.
3. **Conquistar o primeiro objetivo (sangue, torre, dragão, barão, arauto) aumenta quanto a chance de vitória?**
   Tabela Gold: `gold_primeiro_objetivo`, uma linha por objetivo × conquistou ou não.

> Observação: `teamstats` não tem coluna de vitória. Na Silver, a vitória por time será derivada de `participants` + `stats` (tabela `team_win`, uma linha por partida × time), com teste de qualidade para garantir que os 5 jogadores do mesmo time tenham o mesmo resultado.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal |
| Apache Spark | Processamento distribuído |
| PySpark 3.5.3 | Integração entre Python e Spark |
| MinIO | Armazenamento de objetos (compatível com S3) |
| Docker | Containerização do ambiente |
| Parquet | Formato colunar das camadas Bronze, Silver e Gold |
| Pandas | Manipulação e análise de dados |
| PyArrow | Manipulação e interoperabilidade de dados |
| Boto3 | Integração com serviços compatíveis com S3 |
| Jupyter Notebook | Exploração e experimentação |

## Arquitetura

O fluxo segue a arquitetura Medalhão, com o Spark lendo e gravando no MinIO pelo conector `s3a`:

```text
   Kaggle (CSV)
        |
        v
  Landing  ──────  s3a://landing/lol_ranked_matches/   (CSV como veio da fonte)
        |
        v   Spark: schema explícito + linhagem
  Bronze   ──────  s3a://warehouse/bronze/              (Parquet, dado bruto)
        |
        v   Spark: tipagem, deduplicação, validação
  Silver   ──────  s3a://warehouse/silver/              (Parquet particionado)
        |
        v   Spark: agregações + testes de qualidade
  Gold     ──────  s3a://warehouse/gold/                (tabelas de negócio)
```

| Camada | Conteúdo |
|---|---|
| Landing | CSV exatamente como veio da fonte |
| Bronze | Dado bruto com schema explícito (texto) e colunas de linhagem (`_arquivo_origem`, `_data_ingestao`) |
| Silver | Dado tipado, deduplicado e validado |
| Gold | Tabelas para responder às perguntas de negócio |

## Estrutura do projeto

```text
medalhao-lol-ranked-matches/
│
├── docker/
│   ├── .env.example
│   └── initdb/
│       └── docker-compose.yml
│
├── notebooks/
│   ├── 01_bronze.ipynb
│   ├── 02_silver.ipynb
│   └── 03_gold.ipynb
│
├── scripts/
│
├── .gitignore
├── README.md
└── requirements.txt
```

| Diretório/arquivo | Descrição |
|---|---|
| `docker/` | Arquivos relacionados à infraestrutura em containers. |
| `docker/.env.example` | Modelo das variáveis do MinIO (o `.env` real não vai para o Git). |
| `docker/initdb/` | `docker-compose.yml` que sobe o MinIO. |
| `notebooks/` | Um notebook por camada: Bronze, Silver e Gold. |
| `scripts/` | Scripts Python: criação dos buckets, envio à landing e sessão Spark. |
| `requirements.txt` | Dependências Python. |
| `.gitignore` | Arquivos e diretórios ignorados pelo Git. |

## Configuração do ambiente

### Pré-requisitos

- Python 3.10 a 3.12 e Java (JDK) 17.
- Docker Desktop (com o motor em execução) e Docker Compose.
- Git.
- Windows: `winutils.exe` e `hadoop.dll` em `C:\hadoop\bin`, com a variável `HADOOP_HOME=C:\hadoop`.

### 1. Clonar o repositório

```bash
git clone https://github.com/victoriaflb/medalhao-lol-ranked-matches.git

cd medalhao-lol-ranked-matches
```

### 2. Criar um ambiente virtual

```bash
python -m venv .venv
```

Ativar o ambiente virtual:

**Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```powershell
.venv\Scripts\activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar o MinIO

Crie `docker/.env` a partir de `docker/.env.example` e preencha `MINIO_USER` e `MINIO_PASSWORD` (a senha precisa ter pelo menos 8 caracteres). Esse arquivo nunca vai para o Git.

Suba o MinIO, a partir da pasta `docker`:

```powershell
cd docker
docker compose -f initdb/docker-compose.yml --env-file .env up -d
cd ..
```

O console fica em `http://localhost:9001` e a API S3 em `http://localhost:9000`.

Crie os buckets `landing` e `warehouse`:

```powershell
python scripts/create_buckets.py
```

### 5. Obter os dados e enviar para a landing

Baixe a base no Kaggle (link em "Fonte dos dados e licença"), extraia os 7 CSVs em `data/raw/` e envie para o bucket `landing`:

```powershell
python scripts/upload_landing.py
```

### 6. Executar o pipeline

Abra `notebooks/01_bronze.ipynb` no VS Code (kernel do `.venv`) e execute as células. A saída é gravada em `s3a://warehouse/bronze/<tabela>/`, em Parquet. Depois, siga com `02_silver.ipynb` e `03_gold.ipynb`.

## Dependências Python

As principais bibliotecas utilizadas estão declaradas em `requirements.txt`:

```text
pyspark==3.5.3
ipykernel
python-dotenv
pandas>=2.2.2
pyarrow>=16.1.0
boto3>=1.34.136
pytest
```

## Decisões técnicas

- **Schema explícito, tudo como texto na Bronze:** guarda o dado fiel ao original, evita uma passada extra de leitura nos arquivos grandes e impede o Spark de adivinhar tipos errados. A tipagem e os problemas que ela revelar ficam para a Silver.
- **Dois buckets (`landing` e `warehouse`):** separam o dado cru do tratado, permitindo regras diferentes por zona.
- **Gravação com `overwrite`:** torna a Bronze idempotente. A ingestão foi executada duas vezes e as contagens das 7 tabelas permaneceram idênticas (`Idempotente: True`).
- **Parquet com compressão Snappy:** escolhido após o benchmark abaixo.

### Benchmark CSV x Parquet (escolha do codec)

Medição na tabela `stats1` (999.999 linhas), com a mesma agregação nos três formatos (`groupBy("win")` com contagem e soma de `kills`), após uma execução de aquecimento:

| Formato | Tamanho em disco | Tempo da agregação |
|---|---:|---:|
| CSV (landing) | 298,6 MB | 3,36 s |
| Parquet + Snappy | 87,6 MB | 0,34 s |
| Parquet + Gzip | 64,5 MB | 0,57 s |

**Decisão: Parquet com Snappy.** O Parquet reduz o tamanho em cerca de 3,4 vezes e acelera a leitura em cerca de 10 vezes em relação ao CSV. O Gzip comprime cerca de 26% a mais que o Snappy, mas leva cerca de 1,7 vezes mais tempo para ler. Como o pipeline grava uma vez e lê várias vezes (Silver e Gold), a velocidade de leitura pesa mais que o espaço extra economizado.

> Medição feita em uma única máquina local, em uma única tabela; os tempos servem para comparar os formatos entre si, não como valores absolutos.

## Status do desenvolvimento

- [x] Estrutura do repositório e dependências
- [x] MinIO com Docker e buckets `landing` e `warehouse`
- [x] Spark gravando e lendo Parquet no MinIO (`s3a`)
- [x] Landing: CSVs enviados ao MinIO
- [x] Bronze: schema explícito, linhagem e Parquet, com contagens conferidas (CSV x Bronze)
- [x] Bronze: prova de idempotência e comparação CSV x Parquet (escolha do codec)
- [ ] Silver: tipagem, deduplicação, nulos, órfãos e relatório de qualidade
- [ ] Gold: tabelas com granularidade declarada e testes de qualidade
- [ ] Documento de arquitetura

## Objetivo de aprendizado

Este projeto também tem como objetivo consolidar conhecimentos práticos em Engenharia de Dados, especialmente na construção de pipelines, integração entre serviços, processamento distribuído e organização de dados em Data Lakes.

---

<p align="center">
  Desenvolvido por <a href="https://github.com/victoriaflb">victoriaflb</a>
</p>

<p align="center">
  Projeto independente e sem vínculo oficial com a Riot Games.
</p>