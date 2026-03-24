"""OR gate"""


def OR_gate():
    A = int(input("Enter A:  "))
    B = int(input("Enter B:  "))
    if A == 1 or B == 1:
        print(1)
    else:
        print(0)


OR_gate()

"""AND gate"""


def AND_gate():
    A = int(input("Enter A:  "))
    B = int(input("Enter B:  "))
    if A == 1 and B == 1:
        print(1)
    else:
        print(0)


AND_gate()

"""NOT gate"""


def NOT_gate():
    A = int(input("Enter A:  "))
    if A == 1:
        print(0)
    else:
        print(1)


NOT_gate()


"""Ex_OR gate"""


def Ex_OR_gate():
    A = int(input("Enter A: "))
    B = int(input("Enter B: "))
    if A == B:
        print(1)
    else:
        print(0)


Ex_OR_gate()
