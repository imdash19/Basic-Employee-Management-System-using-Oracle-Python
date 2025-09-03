from EmployeeMenu import updateMenu
from EmployeeException import ZeroNegativeError, InvalidChoiceError, InvalidNameError, EmpNotFoundError
import oracledb as db

def updateemployee():
    # Input for employee number
    eno = int(input("Please enter employee number to update employee: "))
    print("-" * 60)
    if(eno <= 0):
        raise ZeroNegativeError

    updateMenu()
    ch = int(input("Please enter your choice to update employee record: "))
    print("-"*60)

    # Connect to Oracle
    con = db.connect("system/oral@localhost/orcl")
    cur = con.cursor()

    match(ch):
        case 1:
            # Input for employee name
            name = input("Enter updated employee name: ")
            print("-" * 60)
            if(name.isalpha() != True):
                raise InvalidNameError

            # Query execute
            uq = "update employee set name = '%s' where eno = %d" %(name, eno)
            cur.execute(uq)

            # Commit changes
            con.commit()

        case 2:
            # Input for employee salary
            sal = float(input("Enter updated employee salary: "))
            print("-" * 60)
            if(sal <= 0):
                raise ZeroNegativeError

            # Query execute
            uq = "update employee set sal = %f where eno = %d" %(sal, eno)
            cur.execute(uq)

            # Commit changes
            con.commit()

        case 3:
            # Input for employee position
            position = input("Enter updated employee position: ")
            print("-" * 60)

            # Query execute
            uq = "update employee set position = '%s' where eno = %d" %(position, eno)
            cur.execute(uq)

            # Commit changes
            con.commit()

        case _:
            raise InvalidChoiceError

    if(cur.rowcount):
        print("Record updated successfully.")
    else:
        raise EmpNotFoundError

    # Close cursor & connection
    cur.close()
    con.close()