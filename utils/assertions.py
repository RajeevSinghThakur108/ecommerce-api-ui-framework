def assert_status_code(response, expected_status: int):
    assert response.status_code == expected_status, f"Expected {expected_status}, got {response.status_code}"


def assert_json_key_present(response_json: dict, key: str):
    assert key in response_json, f"Key '{key}' not found in response JSON"


def assert_text_contains(actual_text: str, expected_substring: str):
    assert expected_substring in actual_text, f"'{expected_substring}' not found in '{actual_text}'"


