def hypotenuse(a, b):
    return (a * a + b * b) ** 0.5


def compare_hypotenuses():
    a1 = int(input())
    b1 = int(input())
    a2 = int(input())
    b2 = int(input())

    h1 = hypotenuse(a1, b1)
    h2 = hypotenuse(a2, b2)

    print(h1)
    print(h2)

    if h1 > h2:
        print("hypotenuse 1 is greater")
    elif h2 > h1:
        print("hypotenuse 2 is greater")
    else:
        print("hypotenuses are equal")


def sort_letters_in_words():
    s = input()
    result = ""
    word = ""

    for ch in s + " ":
        if ch != " ":
            word += ch
        else:
            letters = []
            for c in word:
                letters.append(c)

            i = 0
            while i < len(letters):
                j = i + 1
                while j < len(letters):
                    if letters[j] < letters[i]:
                        letters[i], letters[j] = letters[j], letters[i]
                    j += 1
                i += 1

            for c in letters:
                result += c
            result += " "
            word = ""

    print(result.strip())


compare_hypotenuses()
sort_letters_in_words()
