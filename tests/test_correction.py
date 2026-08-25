from correcao_simulado.correction import compute_results, count_correct


def test_count_correct_case_insensitive_and_blank():
    gabarito = {1: "A", 2: "B", 3: "C"}
    answers = {1: "a", 2: "b", 3: None}
    assert count_correct(gabarito, answers) == 2


def test_compute_results_per_student_metrics():
    gabarito = {1: "A", 2: "B"}
    students = [
        {"nome": "Ana", "respostas": {1: "A", 2: "B"}},
        {"nome": "Bob", "respostas": {1: "A", 2: "A"}},
    ]

    general, per_student = compute_results(gabarito, students)

    assert per_student[0].total_correct == 2
    assert per_student[1].total_correct == 1
    assert per_student[0].mean_percent == 100.0
    assert per_student[1].mean_percent == 50.0
    assert per_student[0].mean_absolute == 1.0
    assert per_student[1].mean_absolute == 0.5


def test_compute_results_general_metrics():
    gabarito = {1: "A", 2: "B"}
    students = [
        {"nome": "Ana", "respostas": {1: "A", 2: "B"}},
        {"nome": "Bob", "respostas": {1: "A", 2: "A"}},
    ]

    general, _ = compute_results(gabarito, students)

    assert general.total_students == 2
    assert general.total_questions == 2
    assert general.mean_correct == 1.5
    assert general.mean_percent == 75.0


def test_compute_results_disambiguates_duplicate_names():
    gabarito = {1: "A"}
    students = [
        {"nome": "Ana", "respostas": {1: "A"}},
        {"nome": "Ana", "respostas": {1: "A"}},
    ]

    _, per_student = compute_results(gabarito, students)

    assert [r.name for r in per_student] == ["Ana (1)", "Ana (2)"]
