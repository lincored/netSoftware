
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
