def get_input(sample_name: str) -> list[str]:
    with open(sample_name) as file:
        input_list = []
        for line in file.readlines():
            input_list.append(int(line.strip()))
        return input_list


def main():
    most_common = {}
    for id in get_input("main.txt"):
        if id in most_common:
            most_common[id] += 1
        else:
            most_common[id] = 1

    sorted_input = list(sorted(most_common.items(), key=lambda item: item[1], reverse=True))
    print(sorted_input)
    total = 1
    for id, _ in sorted_input[-3:]:
        total = total * id
    print(total)


if __name__ == "__main__":
    main()