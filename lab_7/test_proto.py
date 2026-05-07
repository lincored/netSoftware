from pathlib import Path
import json

PROTO = Path("proto/service.proto")
WEEK = "07"


def need(condition, message):
    assert condition, message


def load_variant(week):
    with open("test.json") as f:
        return json.load(f)


def test_proto():
    v = load_variant(WEEK)

    need(PROTO.exists(), f"Создайте .proto файл: {PROTO}")

    text = PROTO.read_text()

    need(v['grpc']['service'] in text,
         "В .proto должен быть сервис из варианта.")
