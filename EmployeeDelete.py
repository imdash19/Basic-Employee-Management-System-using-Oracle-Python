from EmployeeException import ZeroNegativeError, EmpNotFoundError
import oracledb as db

def deleteemployee():
    # Input for employee number
    eno = int(input("Please enter employee number to delete employee record: "))
    if eno <= 0:
        raise ZeroNegativeError

    # Connect to Oracle
    con = db.connect("system/oral@localhost/orcl")
    cur = con.cursor()

    # Query execute
    dq = "delete from employee where eno = %d" %eno
    cur.execute(dq)

    # Commit changes
    con.commit()

    print("-" * 60)
    if cur.rowcount > 0:
        print("Record deleted successfully.")
    else:
        raise EmpNotFoundError
    print("-" * 60)

    # Close cursor & connection
    cur.close()
    con.close()