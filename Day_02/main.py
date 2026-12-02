def get_input(sample_name: str) -> list[str]:
    with open(sample_name) as file:
        input_list = []
        for char in file.readline():
            input_list.append(char)
        return input_list


def main():
    input_text = get_input("main.txt")

    pattern = "roygbv"

    pattern = pattern*len(input_text)

    total_steps = 0
    for char in input_text:
        # print("char", char)
        for idx, mark in enumerate(pattern[total_steps+1:], start=1):
            # print(pattern[total_steps+1:])
            if mark == char:
                total_steps += idx
                break
    print(total_steps)


if __name__ == "__main__":
    main()