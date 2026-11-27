"""Práctica 4.6. Modelo local de los estados del enunciado, sin acceso a GPIO."""


def evaluate(score, state, latch=True):
    if latch and state == 2:
        return 2
    if score >= 0.70:
        return 2
    return int(score >= 0.15)


if __name__ == "__main__":
    first = evaluate(0.78, 0)
    second = evaluate(0.05, first)
    rearmed = evaluate(0.05, 0)
    assert (first, second, rearmed) == (2, 2, 0)
    print("0.78 → 2; 0.05 con latch → 2; 0.05 tras rearme simulado → 0")
