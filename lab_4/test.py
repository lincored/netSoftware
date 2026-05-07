
# Реализуйте здесь простую машину состояний (State Machine).
# Функция должна принимать текущее состояние и событие,
# и возвращать следующее состояние.

def next_state(state: str, event: str) -> str:
    """
    Машина состояний для Saga заказа.
    Требуемые переходы:
    - NEW + PAY_OK -> PAID
    - NEW + PAY_FAIL -> CANCELLED
    """
    transitions = {
        "NEW": {
            "PAY_OK": "PAID",
            "PAY_FAIL": "CANCELLED"
        },
        "PAID": {
            "CONFIRMED": "COMPLETED",
            "TIMEOUT": "CANCELLED"
        },
        "COMPLETED": {},
        "CANCELLED": {
            "RETRY": "NEW"
        }
    }
    
    if state in transitions and event in transitions[state]:
        return transitions[state][event]
    return state  # Нет перехода - остаемся в текущем состоянии

def test_saga_transitions():
    assert next_state("NEW", "PAY_OK") == "PAID", "Состояние NEW + PAY_OK должно переходить в PAID."
    assert next_state("NEW", "PAY_FAIL") == "CANCELLED", "Состояние NEW + PAY_FAIL должно переходить в CANCELLED."

    assert next_state("PAID", "CONFIRMED") == "COMPLETED", "PAID + CONFIRMED -> COMPLETED"
    assert next_state("PAID", "TIMEOUT") == "CANCELLED", "PAID + TIMEOUT -> CANCELLED"
    assert next_state("CANCELLED", "RETRY") == "NEW", "CANCELLED + RETRY -> NEW"

    assert next_state("NEW", "UNKNOWN") == "NEW", "UNKNOWN event in NEW"
    assert next_state("PAID", "UNKNOWN") == "PAID", "UNKNOWN event in PAID"

    print("Все тесты для next_state прошли.")