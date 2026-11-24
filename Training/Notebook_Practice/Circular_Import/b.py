
# print("Starting b.py")

# import a

# def func_b():
#     print("Function B")

# print("Finished b.py")


# print("Starting b.py")

# from a import func_a

# def func_b():
#     print("Function B")


def display_text_b(msg):
    print(msg)

def call_a():
    import a

    a.display_text_a("Hello a! I just imported you")


if __name__ == '__main__':
    call_a()