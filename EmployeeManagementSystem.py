from EmployeeMenu import menu
from EmployeeView import viewallemployee, viewoneemployee
from EmployeeSearch import searchemployee
from EmployeeUpdate import updateemployee
from EmployeeException import ZeroNegativeError, InvalidChoiceError, InvalidNameError, ENOError, EmpNotFoundError
from EmployeeAdd import addemployee
from EmployeeDelete import deleteemployee
import oracledb as db

while True:
    try:
        menu()
        ch = int(input("Please enter your choice: "))
        print("-" * 60)

        match(ch):
            case 1:
                addemployee()
            case 2:
                deleteemployee()
            case 3:
                updateemployee()
            case 4:
                viewoneemployee()
            case 5:
                viewallemployee()
            case 6:
                searchemployee()
            case 7:
                print("Thankyou for using this program.")
                break
            case _:
                raise InvalidChoiceError

    except ZeroNegativeError:
        print("Please don't  enter ZERO or NEGATIVE number as input. Try again.")

    except InvalidChoiceError:
        print("Invalid choice! Please enter a valid option. Try again.")

    except InvalidNameError:
        print("Invalid name! Employee name must contain alphabets only. Try again.")

    except ENOError:
        print("Employee already exists. Try again")

    except EmpNotFoundError:
        print("Employee doesn't exists. Try again")

    except db.DatabaseError as de:
        print("Something went wrong in database connection. Check again: ", de)

    except ValueError:
        print("-" * 60)
        print("Please don't enter STRINGS, ALPHANUMERICS or SPECIAL SYMBOLS as input. Try again.")

    except Exception as e:
        print("-" * 60)
        print("Something went wrong! Please check again", e)

    finally:
        print("-" * 60)
        print("Program executed successfully.")