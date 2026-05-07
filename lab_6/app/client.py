import requests

# 🔥 ОБЯЗАТЕЛЬНО ДЛЯ ТЕСТА
PROJECT_CODE = "reviews-s18"

URL = "http://localhost:8000/graphql"


# ================== PAYLOAD ==================
def build_payload(query: str, variables: dict):
    """
    Формирует корректный GraphQL payload.
    """
    return {
        "query": query,
        "variables": variables
    }


# ================== CLIENT ==================
def send_request(query: str, variables: dict = None):
    """
    Отправляет запрос на GraphQL сервер
    """
    payload = build_payload(query, variables or {})

    try:
        response = requests.post(URL, json=payload)
        result = response.json()
    except Exception as e:
        print("Request failed:", e)
        return None

    # ===== обработка ответа =====
    if "errors" in result:
        print("Errors:")
        for err in result["errors"]:
            print(err)

    if "data" in result:
        print("Data:")
        print(result["data"])

    return result


# ================== EXAMPLES ==================
if __name__ == "__main__":
    # 🔍 QUERY (получить список)
    query = """
    query {
        reviews {
            id
            rating
        }
    }
    """

    send_request(query)

    # ➕ MUTATION (создать)
    mutation = """
    mutation($rating: Int!) {
        createReview(rating: $rating) {
            id
            rating
        }
    }
    """

    variables = {"rating": 5}

    send_request(mutation, variables)
