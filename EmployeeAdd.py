from EmployeeException import ZeroNegativeError, InvalidNameError, ENOError
import oracledb as db

def addemployee():
    # Input for employee number
    eno = int(input("Please enter employee number: "))
    if eno <= 0:
        raise ZeroNegativeError

    # Input for employee name
    name = input("Please enter employee name: ")
    if not name.isalpha():
        raise InvalidNameError

    # Input for salary
    sal = float(input("Please enter employee salary: "))
    if sal <= 0:
        raise ZeroNegativeError

    # Input for position
    position = input("Please enter employee position: ")

    # Connect to Oracle
    con = db.connect("system/oral@localhost/orcl")
    cur = con.cursor()

    # Query execute
    iq = "insert into employee values(%d, '%s', %f, '%s')" %(eno, name, sal, position)
    cur.execute(iq)

    # Commit changes
    con.commit()

    print("-" * 60)
    if cur.rowcount > 0:
        print("Record inserted successfully.")
    else:
        raise ENOError
    print("-" * 60)

    # Close cursor & connection
    cur.close()
    con.close()