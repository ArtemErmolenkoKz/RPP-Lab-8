import os


def final_price(amount: int) -> int:
    if amount <= 0:
        raise ValueError("Сумма заказа должна быть больше нуля")
    if amount >= 5000:
        # Работаем с целыми рублями: // округляет итоговую сумму вниз.
        return amount * 95 // 100
    return amount
