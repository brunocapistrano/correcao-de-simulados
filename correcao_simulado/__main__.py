"""Ponto de entrada da aplicacao (python -m correcao_simulado)."""

from __future__ import annotations

from .config import configure_logging, load_settings
from .correction import compute_results
from .loader import load_gabarito, load_respostas
from .report import report


def main() -> None:
    settings = load_settings()
    configure_logging(settings.log_level)

    gabarito = load_gabarito(settings.data_dir / settings.gabarito_file)
    students = load_respostas(settings.data_dir / settings.respostas_file)

    general, per_student = compute_results(gabarito, students)
    report(general, per_student)


if __name__ == "__main__":
    main()
