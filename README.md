# Correção de Simulados

Aplicação em Python que corrige um simulado a partir de um gabarito e das
respostas dos alunos, calculando as médias e os totais de acertos.

## Funcionalidades

A partir dos arquivos em `data/` (`Gabarito.xlsx` e `Respostas.xlsx`), o
programa exibe no terminal, via `logging`:

1. **Média de acertos geral** (em valor absoluto e em %).
2. **Média de acertos de cada aluno** (em valor absoluto e em %).
3. **Total de acertos de cada aluno**.

## Como funciona

- O gabarito contém 90 questões com a alternativa correta (`A`–`E`).
- As respostas contêm, para cada aluno, a alternativa marcada por questão.
- A comparação é **case-insensitive** (respostas em minúsculas são
  normalizadas para maiúsculas).
- Respostas em branco são contabilizadas como **incorretas**.
- Alunos com nome duplicado são desambiguados (`Nome (1)`, `Nome (2)`) e um
  aviso (`WARNING`) é emitido no log.

### Fórmulas das métricas

| Output | Valor absoluto | Percentual |
| --- | --- | --- |
| Média geral | `Σ acertos_i / N` | `Σ acertos_i / (N × Q) × 100` |
| Média por aluno `i` | `acertos_i / Q` | `acertos_i / Q × 100` |
| Total por aluno `i` | `acertos_i` | — |

Onde `N` é o número de alunos, `Q` o número de questões e `acertos_i` o número
de acertos do aluno `i`.

## Estrutura do projeto

```
.
├── data/                  # Arquivos de entrada (.xlsx)
├── correcao_simulado/     # Código-fonte
│   ├── __init__.py
│   ├── __main__.py        # Entrypoint (python -m correcao_simulado)
│   ├── config.py          # Configuração de paths e logging
│   ├── loader.py          # Leitura/normalização dos .xlsx
│   ├── correction.py      # Correção e métricas
│   └── report.py          # Saída formatada via logger
├── tests/                 # Testes unitários (pytest)
├── requirements.txt       # Dependências de execução
├── requirements-dev.txt   # Dependências de desenvolvimento
├── .env.example           # Exemplo de variáveis de ambiente
├── Dockerfile
└── README.md
```

## Executando sem Docker

Requisitos: Python 3.10+.

```bash
# 1. (opcional) criar e ativar um ambiente virtual
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/macOS
source venv/bin/activate

# 2. instalar as dependências
pip install -r requirements.txt

# 3. executar
python -m correcao_simulado
```

### Testes

```bash
pip install -r requirements-dev.txt
pytest
```

## Executando com Docker

```bash
# build da imagem
docker build -t correcao-de-simulados .

# execução
docker run --rm correcao-de-simulados
```

## Variáveis de ambiente

O projeto funciona sem nenhuma configuração extra. Caso queira ajustar, copie
o `.env.example` para `.env`:

```bash
cp .env.example .env
```

| Variável | Descrição | Padrão |
| --- | --- | --- |
| `DATA_DIR` | Diretório dos arquivos de entrada | `./data` |
| `GABARITO_FILE` | Nome do arquivo de gabarito | `Gabarito.xlsx` |
| `RESPOSTAS_FILE` | Nome do arquivo de respostas | `Respostas.xlsx` |
| `LOG_LEVEL` | Nível de log | `INFO` |

## Exemplo de saída

```
2026-08-24 21:08:54 INFO     correcao_simulado.report - ========================================================================
2026-08-24 21:08:54 INFO     correcao_simulado.report - CORRECAO DO SIMULADO - RESULTADOS
2026-08-24 21:08:54 INFO     correcao_simulado.report - ========================================================================
2026-08-24 21:08:54 INFO     correcao_simulado.report - Media de acertos geral:
2026-08-24 21:08:54 INFO     correcao_simulado.report -     Valor absoluto: 21.77 acertos (media por aluno)
2026-08-24 21:08:54 INFO     correcao_simulado.report -     Percentual:     24.19%
2026-08-24 21:08:54 INFO     correcao_simulado.report - Resultado por aluno:
2026-08-24 21:08:54 INFO     correcao_simulado.report - Aluno                         Total  Media (abs)  Media (%)
2026-08-24 21:08:54 INFO     correcao_simulado.report - -----------------------------------------------------------
2026-08-24 21:08:54 INFO     correcao_simulado.report - Agamedes Redondo                 53       0.5889     58.89%
2026-08-24 21:08:54 INFO     correcao_simulado.report - Plauto Felip                     20       0.2222     22.22%
2026-08-24 21:08:54 INFO     correcao_simulado.report - ...
2026-08-24 21:08:54 INFO     correcao_simulado.report - Userl Civico (1)                  0       0.0000      0.00%
2026-08-24 21:08:54 INFO     correcao_simulado.report - ...
2026-08-24 21:08:54 INFO     correcao_simulado.report - Userl Civico (2)                 32       0.3556     35.56%
2026-08-24 21:08:54 INFO     correcao_simulado.report - Fernanda                          0       0.0000      0.00%
2026-08-24 21:08:54 INFO     correcao_simulado.report - -----------------------------------------------------------
2026-08-24 21:08:54 INFO     correcao_simulado.report - Alunos: 39 | Questoes: 90
2026-08-24 21:08:54 INFO     correcao_simulado.report - ========================================================================
```
