from typing import Dict, Any, Union

class GameEventException(Exception):
    def __init__(self, event_type: str, details: Dict[str, Any]) -> None:
        self.event_type: str = event_type
        self.details: Dict[str, Any] = details
        message: str = f"Game Event: {event_type} | Details: {details}"
        super().__init__(message)

def trigger_death() -> None:
    death_details: Dict[str, Any] = {"reason": "fall", "height": 50}
    raise GameEventException("death", death_details)

try:
    trigger_death()
except GameEventException as e:
    print(f"Подія: {e.event_type}, Деталі: {e.details}")