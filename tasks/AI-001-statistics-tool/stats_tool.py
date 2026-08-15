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

def calculate_mean(user_numbers):
    count = calculate_count(user_numbers)
    summation = calculate_summation(user_numbers)
    mean = float(summation / count)

    return mean

def calculate_median_if_odd(user_numbers):
    count = calculate_count(user_numbers)
    sorted_user_numbers = sorted(user_numbers)
    
    odd_median_index = (count - 1) // 2
    odd_median = sorted_user_numbers[odd_median_index]

    return odd_median

def calculate_median_if_even(user_numbers):
    count = calculate_count(user_numbers)
    sorted_user_numbers = sorted(user_numbers)

    even_median_index_1 = count // 2
    even_median_index_2 = even_median_index_1 - 1

    even_median = float((sorted_user_numbers[even_median_index_1] + sorted_user_numbers[even_median_index_2]) / 2)

    return even_median

def calculate_median(user_numbers):
    count = calculate_count(user_numbers)
    if count % 2 == 0:
        median = calculate_median_if_even(user_numbers)
    else:
        median = calculate_median_if_odd(user_numbers)
    return median

def read_user_input():
    user_numbers = input("Hi, enter your numbers:\n").split(',')

    return user_numbers

def handle_empty_input(user_numbers):
    if len(user_numbers) == 0 or (len(user_numbers) == 1 and user_numbers[0] == ''):
        print("Please, enter at least one number and retry!")
        return True
    return False

def handle_non_number_input(user_numbers):
    for number in user_numbers:
        try:
            float(number)
        except ValueError:
            print("Only numbers allowed!")
            return True
                
    return False

def main():
    user_numbers = read_user_input()

    #   Handling empty inputs:
    if handle_empty_input(user_numbers):
        return
    
    #   Handling non-number inputs:
    if handle_non_number_input(user_numbers):
        return

    #   Convert list elements into float:
    user_numbers = [float(x) for x in user_numbers]

    #   Calculating the stats:
    minimum = calculate_minimum(user_numbers)
    maximum = calculate_maximum(user_numbers)
    count = calculate_count(user_numbers)
    summation = calculate_summation(user_numbers)
    mean = calculate_mean(user_numbers)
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