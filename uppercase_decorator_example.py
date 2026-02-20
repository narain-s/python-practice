def uppercase_decorator(func):
    def wrapper():
        original_result = func()
        modified_result = original_result.upper()
        return modified_result
    return wrapper

@uppercase_decorator
def say_hello():
    return "Hello!"

print(say_hello())

# Python decorator.