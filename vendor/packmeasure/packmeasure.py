def carton_count(units: int, capacity: int) -> int:
    if units < 0 or capacity <= 0:
        raise ValueError("invalid pack dimensions")
    return (units + capacity - 1) // capacity
