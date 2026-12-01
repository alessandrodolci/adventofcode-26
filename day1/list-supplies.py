import os
from math import prod


def multiply_found_ids(ids: list[int], take_most_frequent) -> int:
    return prod(
        sorted(set(ids), key=lambda id: ids.count(id), reverse=take_most_frequent)[:3]
    )


def multiply_three_most_frequent_ids(ids: list[int]) -> int:
    return multiply_found_ids(ids, True)


def multiply_three_least_frequent_ids(ids: list[int]) -> int:
    return multiply_found_ids(ids, False)


with open(
    os.path.join(os.path.dirname(__file__), "input", "input.txt"), "r"
) as input_file:
    ids = [int(line.strip()) for line in input_file.readlines() if line.strip()]

    most_frequent_result = multiply_three_most_frequent_ids(ids)
    print(
        "The result of the multiplication of the most frequent ids is {}".format(
            most_frequent_result
        )
    )

    least_frequent_result = multiply_three_least_frequent_ids(ids)
    print(
        "The result of the multiplication of the least frequent ids is {}".format(
            least_frequent_result
        )
    )
