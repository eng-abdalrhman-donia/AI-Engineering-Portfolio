import math

def calculate_minimum(user_numbers):
    return min(user_numbers)

def calculate_maximum(user_numbers):
    return max(user_numbers)

def calculate_count(user_numbers):
    return len(user_numbers)

def calculate_summation(user_numbers):
    result = 0
    for number in user_numbers:
        result += number
    return result

def calculate_mean(user_numbers, count, summation):
    count = calculate_count(user_numbers)
    summation = calculate_summation(user_numbers)
    mean = float(summation / count)

    return mean

def calculate_median_if_odd(user_numbers, count):
    count = calculate_count(user_numbers)
    sorted_user_numbers = sorted(user_numbers)
    
    odd_median_index = (count - 1) // 2
    odd_median = sorted_user_numbers[odd_median_index]

    return odd_median

def calculate_median_if_even(user_numbers, count):
    count = calculate_count(user_numbers)
    sorted_user_numbers = sorted(user_numbers)

    even_median_index_1 = count // 2
    even_median_index_2 = even_median_index_1 - 1

    even_median = float((sorted_user_numbers[even_median_index_1] + sorted_user_numbers[even_median_index_2]) / 2)

    return even_median

def calculate_median(user_numbers):
    count = calculate_count(user_numbers)
    if count % 2 == 0:
        median = calculate_median_if_even(user_numbers, count)
    else:
        median = calculate_median_if_odd(user_numbers, count)
    return median

def read_input():
    with open("user_numbers.txt", "r") as file:
            user_numbers = file.read().splitlines()

    return user_numbers

def handle_empty_input(user_numbers):
    if len(user_numbers) == 0:
        raise ValueError("Please, enter at least one number and retry!")

def handle_no_number_input(user_numbers):
    for number in user_numbers:
            try:
                val = int(number)
            except ValueError:
                try:
                    val = float(number)
                except ValueError:
                    raise ValueError("Please, enter only numbers then retry!")

def main():
    user_numbers = read_input()

    #   Handling empty inputs:
    handle_empty_input(user_numbers)

    #   Handling non-number inputs:
    handle_no_number_input(user_numbers)

    user_numbers = [float(x) for x in user_numbers]

    #   Calculating the stats:
    minimum = calculate_minimum(user_numbers)
    maximum = calculate_maximum(user_numbers)
    count = calculate_count(user_numbers)
    summation = calculate_summation(user_numbers)
    mean = calculate_mean(user_numbers, count, summation)
    median = calculate_median(user_numbers)

    #   Now, printing the stats:
    print(f"Minimum: {minimum}")
    print(f"Maximum: {maximum}")
    print(f"Count: {count}")
    print(f"Summation: {summation}")
    print(f"Mean: {mean}")
    print(f"Median: {median}")

if __name__ == "__main__":
    main()