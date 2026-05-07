from pathlib import Path
import json

SCHEMA = Path("schema.graphql")
VARIANT_FILE = Path("test.json")


def load_variant():
    assert VARIANT_FILE.exists(), "Файл test.json не найден"
    with open(VARIANT_FILE) as f:
        return json.load(f)


def need(condition, message):
    assert condition, message


def test_schema_exists():
    v = load_variant()

    # Проверка существования файла схемы
    need(SCHEMA.exists(), f"Создайте GraphQL схему: {SCHEMA}")

    text = SCHEMA.read_text()

    # Проверка типа
    need(v['graphql']['type'] in text,
         "В схеме должен быть тип из варианта.")

    # Проверка mutation
    need(v['graphql']['mutation'] in text,
         "В схеме должна быть мутация из варианта.")
