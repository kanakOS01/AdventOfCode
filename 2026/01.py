from collections import Counter


def read_input():
    with open("2026/input/01.txt") as f:
        return f.read().strip()


def part1(inp: list[int]):
    cnt = Counter(inp)
    lst = []
    for k, v in cnt.items():
        lst.append((v, k))

    lst.sort()
    res = lst[-1][1] * lst[-2][1] * lst[-3][1]
    return res


def part2(inp: list[int]):
    cnt = Counter(inp)
    lst = []
    for k, v in cnt.items():
        lst.append((v, k))

    lst.sort()
    res = lst[0][1] * lst[1][1] * lst[2][1]
    return res


def main():
    inp = read_input()
    inp_list = list(map(int, inp.split("\n")))
    print(part1(inp_list))
    print(part2(inp_list))




if __name__ == "__main__":
    main()