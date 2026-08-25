"""Correção do simulado e cálculo das métricas solicitadas."""

from __future__ import annotations

import logging
from collections import Counter
from typing import NamedTuple

logger = logging.getLogger(__name__)


class StudentResult(NamedTuple):
    name: str
    total_correct: int
    total_questions: int
    mean_absolute: float
    mean_percent: float


class GeneralResult(NamedTuple):
    mean_correct: float
    mean_percent: float
    total_students: int
    total_questions: int


def count_correct(gabarito: dict[int, str], answers: dict[int, str | None]) -> int:
    total = 0
    for questao, alternativa in gabarito.items():
        resposta = answers.get(questao)
        if resposta is not None and resposta.upper() == alternativa.upper():
            total += 1
    return total


def _disambiguate(students: list[dict]) -> list[dict]:
    name_counts = Counter(student["nome"] for student in students)
    seen: dict[str, int] = {}

    disambiguated = []
    for student in students:
        name = student["nome"]
        seen[name] = seen.get(name, 0) + 1

        if name_counts[name] > 1 and seen[name] == 1:
            logger.warning(
                "Nome de aluno duplicado: '%s' aparece %d vezes",
                name,
                name_counts[name],
            )

        display = f"{name} ({seen[name]})" if name_counts[name] > 1 else name
        disambiguated.append(
            {"name": display, "answers": student["respostas"]}
        )

    return disambiguated


def compute_results(
    gabarito: dict[int, str], students: list[dict]
) -> tuple[GeneralResult, list[StudentResult]]:
    total_questions = len(gabarito)
    disambiguated = _disambiguate(students)

    per_student: list[StudentResult] = []
    total_correct_sum = 0

    for student in disambiguated:
        correct = count_correct(gabarito, student["answers"])
        total_correct_sum += correct
        per_student.append(
            StudentResult(
                name=student["name"],
                total_correct=correct,
                total_questions=total_questions,
                mean_absolute=correct / total_questions,
                mean_percent=correct / total_questions * 100,
            )
        )

    total_students = len(per_student)
    general = GeneralResult(
        mean_correct=total_correct_sum / total_students,
        mean_percent=total_correct_sum / (total_students * total_questions) * 100,
        total_students=total_students,
        total_questions=total_questions,
    )

    return general, per_student
