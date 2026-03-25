from typing import  Union

class InsufficientResourcesException(Exception):
    """A main exception class"""
    def __init__(self, required_resource: str, required_amount: Union[int, float], current_amount: Union[int, float]) -> None:
        self.required_resource: str = required_resource
        self.required_amount: Union[int, float] = required_amount
        self.current_amount: Union[int, float] = current_amount
        message: str = f"Missing {required_resource}: need {required_amount}, have {current_amount}"
        super().__init__(message)

def build_house(wood_needed: int, player_wood: int) -> None:
    """A building house func"""
    if player_wood < wood_needed:
        raise InsufficientResourcesException("wood", wood_needed, player_wood)
    print("Будинок побудовано!")

try:
    build_house(100, 45)
except InsufficientResourcesException as e:
    print(f"Не вистачає: {e.required_amount - e.current_amount} одиниць ресурсу {e.required_resource}")