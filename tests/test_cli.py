from envguard.cli import check_env_sync, parse_env_keys, scan_secrets


def test_parse_env_keys(tmp_path):
    env_file = tmp_path / ".env"
    env_file.write_text("# comment\nAPI_KEY=12345\nDEBUG=true\n", encoding="utf-8")
    assert parse_env_keys(str(env_file)) == {"API_KEY", "DEBUG"}


def test_check_env_sync(tmp_path):
    env_file = tmp_path / ".env"
    example_file = tmp_path / ".env.example"
    env_file.write_text("API_KEY=12345\n", encoding="utf-8")
    example_file.write_text("API_KEY=\nDB_URL=\n", encoding="utf-8")
    assert check_env_sync(str(env_file), str(example_file)) is False


def test_scan_secrets_clean(tmp_path):
    code_file = tmp_path / "app.py"
    code_file.write_text("print('hello world')\n", encoding="utf-8")
    assert scan_secrets(str(tmp_path)) is True
