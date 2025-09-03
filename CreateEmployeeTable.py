import oracledb as db

def createTable():
    # Connect to Oracle
    con = db.connect(user="system", password="oral", dsn="localhost/orcl")
    cur = con.cursor()

    # Create table query
    cq = """create table employee (
        eno number(3) primary key,
        name varchar2(50) not null,
        sal number(10,2) not null,
        position varchar(20) not null)"""
    cur.execute(cq)

    print("Table created successfully.")
    print("-" * 60)

    # Close cursor & connection
    cur.close()
    con.close()

createTable()