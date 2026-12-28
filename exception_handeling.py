

def try_catch():
    try:
        a= int(input("Enter the number: "))
        b= int(input("Enter the number: "))

        result=a/b
        print(result)   

    except ZeroDivisionError:
        print("You cannot enter number 0 as a denominator")

    except ValueError:
        print("Invalid input! Please enter a valid integer.")

    except Exception:
        print("enter the corect number")

    finally:
        print("program ended.......")

    

try_catch()

# ---------------------------------------------------------------------------------------------- 
# Raise

def raise_exception():
    age = input("Enter the age between 5 and 9 (or exit to leave): ")
    if age.lower() == "exit":
        print("Exiting....")
        return

    age = int(age)
    if age < 5 or age > 9:
        raise ValueError ("You should enter a numnber between 5 and 9")
    print(age)

try:
    raise_exception()
except Exception as e:
    print((e))

