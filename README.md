# ⚔️ Medalhão LoL Ranked Matches

<p align="center">
  <img src="https://giffiles.alphacoders.com/526/52696.gif" width="700">
</p>

<p align="center">
  <strong>Data Engineering • Apache Spark • MinIO • Data Lake</strong>
</p>

## Sobre o projeto

O **Medalhão LoL Ranked Matches** é um projeto de Engenharia de Dados voltado à construção de um pipeline para processamento e armazenamento de dados de partidas ranqueadas (*Ranked Matches*) do League of Legends.

A proposta é explorar tecnologias utilizadas em arquiteturas modernas de dados, desenvolvendo um ambiente de processamento distribuído com Apache Spark e armazenamento de objetos com MinIO.

O projeto está em desenvolvimento.

## Objetivos

- Estruturar um ambiente de Engenharia de Dados utilizando Docker.
- Configurar o Apache Spark para processamento de dados.
- Utilizar o MinIO como armazenamento de objetos compatível com S3.
- Desenvolver processos de ingestão e transformação de dados.
- Implementar a organização dos dados na camada Bronze.
- Explorar ferramentas do ecossistema Python para análise e manipulação de dados.

## Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python | Linguagem principal |
| Apache Spark | Processamento distribuído |
| PySpark | Integração entre Python e Spark |
| MinIO | Armazenamento de objetos |
| Docker | Containerização do ambiente |
| Pandas | Manipulação e análise de dados |
| PyArrow | Manipulação e interoperabilidade de dados |
| Boto3 | Integração com serviços compatíveis com S3 |
| Jupyter Notebook | Exploração e experimentação |

## Arquitetura

A arquitetura está sendo construída com foco na integração entre processamento distribuído e armazenamento de objetos.

Fluxo conceitual inicial:

```text
       Fonte de dados
             |
             v
      Ingestão de dados
             |
             v
      Apache Spark
        (PySpark)
             |
             v
       Processamento
             |
             v
          MinIO
       (Data Lake)
             |
             v
       Bronze Layer
```

**Camada Bronze:** destinada ao armazenamento inicial dos dados ingeridos, preservando sua estrutura de origem para possibilitar etapas posteriores de processamento.

*O fluxo representa a arquitetura proposta, não necessariamente todas as etapas já implementadas.*

## Estrutura do projeto

```text
medalhao-lol-ranked-matches/
│
├── docker/
│   └── initdb/
│
├── notebooks/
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
| `docker/initdb/` | Scripts de inicialização do banco de dados. |
| `notebooks/` | Ambiente de exploração e experimentação de dados. |
| `scripts/` | Scripts Python para execução de processos do projeto. |
| `requirements.txt` | Dependências Python. |
| `.gitignore` | Arquivos e diretórios ignorados pelo Git. |

## Configuração do ambiente

### Pré-requisitos

- Python 3.10 ou superior.
- Docker.
- Docker Compose.
- Git.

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

## Status do desenvolvimento

- [x] Estrutura inicial do repositório.
- [x] Configuração inicial das dependências Python.
- [ ] Configuração do ambiente MinIO.
- [ ] Configuração e integração com Apache Spark.
- [ ] Implementação da ingestão de dados.
- [ ] Implementação do armazenamento na camada Bronze.
- [ ] Desenvolvimento das transformações de dados.
- [ ] Testes e validação do pipeline.

## Objetivo de aprendizado

Este projeto também tem como objetivo consolidar conhecimentos práticos em Engenharia de Dados, especialmente na construção de pipelines, integração entre serviços, processamento distribuído e organização de dados em Data Lakes.

---

<p align="center">
  Desenvolvido por <a href="https://github.com/victoriaflb">victoriaflb</a>
</p>

<p align="center">
  Projeto independente e sem vínculo oficial com a Riot Games.
</p>