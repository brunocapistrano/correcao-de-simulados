import pandas as pd
import pytest

from correcao_simulado.loader import load_gabarito, load_respostas


@pytest.fixture
def gabarito_path(tmp_path):
    frame = pd.DataFrame({"Questão": [1, 2, 3], "Gabarito": ["A", "B", "C"]})
    path = tmp_path / "Gabarito.xlsx"
    frame.to_excel(path, index=False)
    return path


@pytest.fixture
def respostas_path(tmp_path):
    frame = pd.DataFrame(
        {
            "aluno_nome": ["Ana", "Ana", "Ana", "Bob", "Bob", "Bob"],
            "num_exercicio": [1, 2, 3, 1, 2, 3],
            "resp_aluno": ["a", "b", "", "a", "x", "c"],
        }
    )
    path = tmp_path / "Respostas.xlsx"
    frame.to_excel(path, index=False)
    return path


def test_load_gabarito(gabarito_path):
    assert load_gabarito(gabarito_path) == {1: "A", 2: "B", 3: "C"}


def test_load_respostas_groups_students(respostas_path):
    students = load_respostas(respostas_path)
    assert len(students) == 2
    assert students[0]["nome"] == "Ana"
    assert students[0]["respostas"] == {1: "A", 2: "B", 3: None}
    assert students[1]["nome"] == "Bob"
