# ~~~~~ HELPER FUNCTIONS AND IMPORTS~~~~~
def add(numOne, numTwo):
    return numOne + numTwo


def subtract(numOne, numTwo):
    return numOne - numTwo


def multiply(numOne, numTwo):
    return numOne * numTwo


def divide(numOne, numTwo):
    return numOne / numTwo



# ~~~~~ MAIN FUNCTION DEFINITION ~~~~~
def main():
    calcOn = True

    while calcOn:
        print("Would you like to perform a calculation? (no to exit) ")
        userChoice = input(" --> ").lower()
        if userChoice == "no":
            calcOn = False
        else:
            print("Enter a number")
            numOne = float(input(" --> "))
            print("Enter an operation")
            operation = input(" --> ")
            print("Enter another number")
            numTwo = float(input(" --> "))

            # "" --> double quotes
            # '' --> single quotes
            # `` --> jS format string

            # f"Your equation is {numOne} {operation} {numTwo}" --> Python version
            # `Your equation is ${numOne} ${operation} ${numTwo}` --> JS version


            # print(f"Your equation is {numOne} {operation} {numTwo}")
            # print("Your operation is " + str(numOne) + " " + operation + " " + str(numTwo))

            if operation == "+":
                print(add(numOne, numTwo))
            elif operation == "-":
                print(subtract(numOne, numTwo))
            elif operation == "*":
                print(multiply(numOne, numTwo))
            elif operation == "/":
                print(divide(numOne, numTwo))
            else:
                print("Not a valid operation!")



# ~~~~~ MAIN FUNCTION CALL ~~~~~
main()