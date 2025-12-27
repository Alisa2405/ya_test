
import pytest
from disk import create_folder, get_folder_info

#позитивный тест
def test_create_folder_success():
    folder_name = "test_folder_api"

    response = create_folder(folder_name)

    assert response.status_code == 201 or response.status_code == 200

    folder_info = get_folder_info(folder_name)
    assert folder_info.status_code == 200

#отрицательный тест
@pytest.mark.parametrize(
    "folder_name, expected_status",
    [
        ("", 400),                  # пустое имя
        ("///", 400),               # некорректный путь
        ("test_folder_api", 409),   # папка уже существует
    ]
)