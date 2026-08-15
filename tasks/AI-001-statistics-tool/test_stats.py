'''
My manager taught me how to automate tests.
The idea is to import our python file in another test file.
The test file defines a check function, which takes three parameters (I will rename them for more readability):
1. test_title: name of the test (e.g., test_median_of_odd_list).
2. code_result: the result of my code.
3. expected_result: the right result we must see.

Then it checks if our code gives the expected result:
1. if True -> our code works fine for this test.
2. if False -> our code gives wrong results for this test.
'''
#   Import stats_tool file (the entire file not specific method for test scalability):
import stats_tool

#   Writing the check function:
def check(test_title, code_result, expected_result):
    if code_result == expected_result:
        print(f"Test {test_title}:\nis PASSED!")
    else:
        print(f"Test {test_title}:\nis FAILED")
        print(f"Expected: {expected_result}, Your code result: {code_result}")

# --- Test 1: test median for even values ---
check("Test median for even values", stats_tool.calculate_median([1, 2, 3, 4]), 2.5)

# --- Test 2: test if our code handles empty inputs properly ---
check("Test if our code handles empty inputs properly", stats_tool.handle_empty_input([]), True)

# --- Test 3: test if our code handles non-number inputs ---
check("Test if our code handles non-number inputs", stats_tool.handle_non_number_input([1, 3, "hello"]), True)

# --- Test 4: valid input should NOT be flagged as empty ---
check("valid input is not empty", stats_tool.handle_empty_input(['1', '2']), False)
