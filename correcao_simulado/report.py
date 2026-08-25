"""Apresentacao dos resultados no terminal via logger."""

from __future__ import annotations

import logging

logger = logging.getLogger(__name__)


def report(general, per_student) -> None:
    log = logger.info

    log("")
    log("=" * 72)
    log("CORRECAO DO SIMULADO - RESULTADOS")
    log("=" * 72)

    log("Media de acertos geral:")
    log("    Valor absoluto: %.2f acertos (media por aluno)", general.mean_correct)
    log("    Percentual:     %.2f%%", general.mean_percent)

    log("")
    log("Resultado por aluno:")
    header = f"{'Aluno':<28} {'Total':>6} {'Media (abs)':>12} {'Media (%)':>10}"
    log(header)
    log("-" * len(header))

    for result in per_student:
        log(
            "%-28s %6d %12.4f %9.2f%%",
            result.name,
            result.total_correct,
            result.mean_absolute,
            result.mean_percent,
        )

    log("-" * len(header))
    log(
        "Alunos: %d | Questoes: %d",
        general.total_students,
        general.total_questions,
    )
    log("=" * 72)
