from collections import Counter
from functools import reduce


def most_frequent(ids, limit=3):
    return Counter(ids).most_common(limit)


def least_frequent(ids, limit=3):
    most_common = Counter(ids).most_common()
    last_index = limit * -1
    return most_common[last_index:]


def multiply_together(tuples) -> int:
    return reduce(
        lambda x, y: x * y,
        [int(i[0]) for i in tuples]
    )


if __name__ == '__main__':
    with open("./day1_input.txt", "r") as raw:
        raw_ids = [i.strip() for i in raw.readlines()]
    top_three = most_frequent(raw_ids)
    answer = multiply_together(top_three)
    print(f'Most frequent ids: {top_three}. \nMultiplied together:{answer}')

    bottom_three = least_frequent(raw_ids)
    answer2 = multiply_together(bottom_three)
    print(f'Least frequent ids: {bottom_three}. \nMultiplied together:{answer2}')
