def greet(name):
    return f"Hi there, {name}! Welcome."


def farewell(name):
    return f"Goodbye, {name}!"


if __name__ == "__main__":
    print(greet("world"))
    print(farewell("world"))


def shout(name):
    return greet(name).upper()
IMPORTANT = "do not lose me"
