def calc():
    first = None
    second = None

    try:    
        first = int(input("please enter the number :"))
        second = int(input("please enter the numbre :"))

        add(first,second)
        sub(first,second)
        multiply(first,second)
        division(first,second)

    except Exception as e:
        print(e)
def add(first,second):
    add = first + second
    print(add)

def sub(first,second):
    sub = first - second
    print(sub)

def multiply(first,second):
    multi = first * second
    print(multi)
def division(first,second):
    division = first / second
    print
    (division)
calc()


