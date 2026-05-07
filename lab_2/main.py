from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, create_model
from pathlib import Path
import json

app = FastAPI()

# ---------------------------
# Загрузка variant.json
# ---------------------------

VARIANT_PATH = Path(__file__).resolve().parent / "variant.json"

with open(VARIANT_PATH) as f:
    variant = json.load(f)

resource = variant["resource"]
extra = variant["extra_field"]

type_map = {
    "str": str,
    "int": int,
    "float": float,
    "bool": bool
}

extra_type = type_map[extra["type"]]
extra_name = extra["name"]

# ---------------------------
# Pydantic модель
# ---------------------------

ItemBase = create_model(
    "ItemBase",
    name=(str, ...),
    **{extra_name: (extra_type, ...)}
)

Item = create_model(
    "Item",
    id=(int, ...),
    name=(str, ...),
    **{extra_name: (extra_type, ...)}
)

# ---------------------------
# Хранилище
# ---------------------------

db = {}
current_id = 1

# ---------------------------
# CREATE
# ---------------------------

@app.post(f"/{resource}", status_code=status.HTTP_201_CREATED)
def create_item(item: ItemBase):
    global current_id

    data = item.model_dump()
    data["id"] = current_id

    db[current_id] = data
    current_id += 1

    return data


# ---------------------------
# READ ALL
# ---------------------------

@app.get(f"/{resource}")
def get_items():
    return list(db.values())


# ---------------------------
# READ ONE
# ---------------------------

@app.get(f"/{resource}/{{item_id}}")
def get_item(item_id: int):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")

    return db[item_id]


# ---------------------------
# UPDATE (PUT)
# ---------------------------

@app.put(f"/{resource}/{{item_id}}")
def update_item(item_id: int, item: ItemBase):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")

    data = item.model_dump()
    data["id"] = item_id

    db[item_id] = data
    return data


# ---------------------------
# DELETE
# ---------------------------

@app.delete(f"/{resource}/{{item_id}}")
def delete_item(item_id: int):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")

    del db[item_id]
    return {"detail": "deleted"}
