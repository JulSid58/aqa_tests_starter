def has_duplicate_slow(numbers, with_count=False):
    comparisons = 0

    for i in range(len(numbers)):
        for j in range(i + 1, len(numbers)):
            comparisons += 1
            if numbers[i] == numbers[j]:
                return (True, comparisons) if with_count else True

    return (False, comparisons) if with_count else False


def has_duplicate(numbers, with_count=False):
    counts = {}
    steps = 0

    for number in numbers:
        steps += 1
        counts[number] = counts.get(number, 0) + 1
        if counts[number] == 2:
            return (True, steps) if with_count else True

    return (False, steps) if with_count else False


def has_duplicate_set(numbers):
    seen = set()
    for number in numbers:
        if number in seen:
            return True
        seen.add(number)
    return False


if __name__ == "__main__":
    numbers = list(range(100))

    print("Slow algorithm:", has_duplicate_slow(numbers, with_count=True))
    print("Fast algorithm:", has_duplicate(numbers, with_count=True))


def duplicate_ids(numbers):
    counts = {}

    for number in numbers:
        counts[number] = counts.get(number, 0) + 1

    result = []

    for number in counts:
        if counts[number] >= 2:
            result.append(number)

    return result
