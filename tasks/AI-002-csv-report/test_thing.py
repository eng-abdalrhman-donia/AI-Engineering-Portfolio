import thing

def check(name, got, wanted):
    if got == wanted:
        print(f"Test: {name} passed")
    else:
        print(f"Test: {name} failed, we want {wanted} and we got {got}")

def main():
    check("test double", thing.double_it(2), 4)

if __name__ == "__main__":
    main()