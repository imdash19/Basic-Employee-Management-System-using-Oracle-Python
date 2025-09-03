from EmployeeException import ZeroNegativeError, EmpNotFoundError
import oracledb as db

def viewoneemployee():
    # Input for employee number
    eno = int(input("Please enter employee number to view employee: "))
    if(eno <= 0):
        raise ZeroNegativeError

    # Connect to Oracle
    con = db.connect("system/oral@localhost/orcl")
    cur = con.cursor()

    # Query execute
    vq = "select * from employee where eno = %d" %eno
    cur.execute(vq)
    record = cur.fetchone()

    if(record):
        for val in record:
            print(val, end="\t")
        print()
    else:
        raise EmpNotFoundError

    # Close cursor & connection
    cur.close()
    con.close()

def viewallemployee():
    # Connect to Oracle
    con = db.connect("system/oral@localhost/orcl")
    cur = con.cursor()

    # Query execute
    vq = "select * from employee"
    cur.execute(vq)
    records = cur.fetchall()

    if(records):
        for record in records:
            for val in record:
                print(val, end="\t")
            print()
    else:
        raise EmpNotFoundError

    # Close cursor & connection
    cur.close()
    con.close()