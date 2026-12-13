from app import Figure


def test_get_angles_without_assert():
    # Код виконується, але результат не перевіряється
    Figure("трикутник", 1).get_angles
