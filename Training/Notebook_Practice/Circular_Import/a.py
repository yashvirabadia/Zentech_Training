
# print("Starting a.py")

# import b

# def func_a():
#     print("Function A")

# func_a()

# print("Finished a.py")


# print("Starting a.py")

# from b import func_b

# def func_a():
#     print("Function A")

def display_text_a(msg):
    print(msg)


def call_b():
    import b

    b.display_text_b("Hello b! I just imported you")


if __name__ == '__main__':
    call_b()
