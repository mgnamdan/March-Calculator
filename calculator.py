# ~~~~~ HELPER FUNCTIONS AND IMPORTS~~~~~
def add(numOne, numTwo):
    return numOne + numTwo


def subtract(numOne, numTwo):
    return numOne - numTwo


def multiply(numOne, numTwo):
    return numOne * numTwo


def divide(numOne, numTwo):
    try:
        return numOne / numTwo
    except ZeroDivisionError:
        return "You can't divide by zero!"



# ~~~~~ MAIN FUNCTION DEFINITION ~~~~~
def main():
    calcOn = True
    continued = False
    result = 0

    operations = {"+": add,
                  "-": subtract,
                  "*": multiply,
                  "/": divide}

    while calcOn:
        print("Enter an equation")
        eqIn = input(" --> ")
        chunks = []
        start = 0
        stop = -1

        for idx in range(len(eqIn)):
            if eqIn[idx] in operations.keys():
                stop = idx
                chunk = eqIn[start:stop].replace(" ", "")
                chunks.append(chunk)
                chunks.append(eqIn[idx])
                start = idx + 1
            if idx == len(eqIn) - 1:
                stop = len(eqIn)
                chunk = eqIn[start:stop].replace(" ", "")
                chunks.append(chunk)

        print(chunks)
        eqIn = chunks

        if continued:
            numOne = result
        else:
            numOne = float(eqIn[0])
            
        for idx in range(len(eqIn)):
            if eqIn[idx] in operations.keys():
                numTwo = float(eqIn[idx+1])
                numOne = operations[eqIn[idx]](numOne, numTwo)
                if numOne == "You can't divide by zero!":
                    break
            else:
                continue

        result = numOne

        print(result)

        print("Would you like to perform another calculation? (no to exit) ")
        userChoice = input(" --> ").lower()
        
        if userChoice == "no" or userChoice == "n":
            calcOn = False
        else:
            print("Would you like to continue with your last result? (y/n)")
            contChoice = input(" --> ").lower()
            if contChoice == "yes" or contChoice == "y":
                continued = True
            else:
                continued = False

            



# ~~~~~ MAIN FUNCTION CALL ~~~~~
main()