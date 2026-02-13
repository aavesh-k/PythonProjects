print("\n----- Simple Calculator -----\n")
print("* Press + to add numbers *")
print("* Press - to substract numbers *")
print("* Press * to multiply numbers *")
print("* Press / to divide numbers *")
print("* Press q to quit *\n")

class NotAOperation(Exception):
    pass

while True:
    try:
        operation = input("Enter the operation you want to perform ('q' to quit) : ")

        if operation.lower() == 'q':
            print("\n* Calculator Closed! Goodbye! *\n")
            break

        if operation not in ['+', '-', '*', '/', 'q']:
            raise NotAOperation("Operation supported '+', '-', '*', '/', 'q'")
        
        inp1 = int(input("Enter first number : "))
        inp2 = int(input("Enter second number : "))

        match operation:
            case '+':
                print(f'The result is {inp1 + inp2}')
            case '-':
                print(f'The result is {inp1 - inp2}')
            case '*':
                print(f'The result is {inp1 * inp2}')
            case '/':
                print(f'The result is {inp1 / inp2}')

    except NotAOperation as e:
        print(f"Not a valid operation : {e}")
    except ValueError:
        print("Error: Enter valid value!")
    except ZeroDivisionError:
        print("Error: You can't divide by zero!")
    except Exception as e:
        print("Error: Please enter a valid integer number!", e)

