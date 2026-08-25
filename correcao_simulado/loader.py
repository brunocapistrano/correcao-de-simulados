"""Leitura e normalização dos arquivos de entrada (.xlsx)."""

from __future__ import annotations

import logging
from pathlib import Path

import pandas as pd

logger = logging.getLogger(__name__)


def _clean_name(value: object) -> str:
    if pd.isna(value):
        return ""
    return str(value).strip()


def _clean_answer(value: object) -> str | None:
    if pd.isna(value):
        return None
    text = str(value).strip()
    return text.upper() if text else None


def load_gabarito(path: Path) -> dict[int, str]:
    logger.info("Lendo gabarito: %s", path)

    frame = pd.read_excel(path, engine="openpyxl")
    frame.columns = ["questao", "gabarito"]

    gabarito: dict[int, str] = {}
    for _, row in frame.iterrows():
        questao = int(row["questao"])
        alternativa = _clean_answer(row["gabarito"])
        if alternativa is None:
            logger.warning("Questão %d sem alternativa no gabarito", questao)
            continue
        gabarito[questao] = alternativa

    logger.info("Gabarito carregado com %d questões", len(gabarito))
    return gabarito


def load_respostas(path: Path) -> list[dict]:
    logger.info("Lendo respostas: %s", path)

    frame = pd.read_excel(path, engine="openpyxl")
    frame.columns = ["aluno_nome", "num_exercicio", "resp_aluno"]

    students: list[dict] = []
    current: dict | None = None

    for _, row in frame.iterrows():
        questao = int(row["num_exercicio"])

        if current is None or questao == 1:
            current = {
                "nome": _clean_name(row["aluno_nome"]),
                "respostas": {},
            }
            students.append(current)

        current["respostas"][questao] = _clean_answer(row["resp_aluno"])

    total_brancos = sum(
        1
        for student in students
        for resposta in student["respostas"].values()
        if resposta is None
    )
    if total_brancos:
        logger.warning(
            "%d respostas em branco encontradas (contabilizadas como incorretas)",
            total_brancos,
        )

    logger.info("Respostas carregadas: %d alunos", len(students))
    return students
