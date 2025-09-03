from EmployeeException import ZeroNegativeError, EmpNotFoundError
import oracledb as db

def searchemployee():
    # Input for employee number
    eno = int(input("Please enter employee number to search employee: "))
    print("-"*60)
    if(eno <= 0):
        raise ZeroNegativeError

    # Connect to Oracle
    con = db.connect("system/oral@localhost/orcl")
    cur = con.cursor()

    # Query execute
    sq = "select * from employee where eno = %d" %eno
    cur.execute(sq)
    row = cur.fetchone()

    if(row > 0):
        print("Employee exists.")
    else:
        raise EmpNotFoundError

    # Close cursor & connection
    cur.close()
    con.close()