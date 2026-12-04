def deco_ex(func):
    def wrapper():
        print('Before')
        func()
        print('After')
    return wrapper

@deco_ex
def greet():
    print('Hello World')

greet()