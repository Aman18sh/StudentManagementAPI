import psycopg2
from flask import Flask, jsonify,abort, request
from psycopg2.extras import RealDictCursor
from config import db_config

app = Flask(__name__)

def get_db_connection():
    conn = psycopg2.connect(**db_config)
    return conn


@app.route('/students',methods=['Get'])
def list_students():
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    print(cur)
    cur.execute('select studid,name,email,phone From dept.students order by studid')
    rows = cur.fetchall()
    cur.close
    conn.close()
    return jsonify(rows)

    # return '<br>'.join([str(s) for s in students])

# ====================================================================================
# fetch student by id

@app.route('/students/<int:studid>',methods=['GET'])

def studentid(studid):
    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    print(cur)
    cur.execute('select * From dept.students where studid = %s;',(studid,))
    rows = cur.fetchone()
    cur.close()
    conn.close()
    return jsonify(rows)    

# Insert Method ======================================================================

# insert new student
@app.route('/students',methods=['POST'])

def create_student():
    data = request.get_json()

    if not data or 'name' not in data:
        abort(400,description='student name is required')

    studid = data.get("studid")
    name = data.get("name")
    email = data.get("email")
    phone = data.get('phone')

    conn  = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        '''
        Insert into dept.students (studid,name,email,phone)
        values (%s,%s,%s,%s)
        returning studid,name,email,phone;''',(studid,name,email,phone)

    )

    new_student = cur.fetchone()
    conn.commit()   # save changes permanently to database
    cur.close()
    conn.close()

    return jsonify(new_student),201


# Update Method ====================================================================================================================================

# update student by id
@app.route('/students/<int:studid>',methods=['PUT'])
def update_student(studid):
    data = request.get_json()
    if not data:
        abort(400,description='No update data provided')

    name = data.get('name')
    email = data.get('email')
    phone = data.get('phone')

    conn = get_db_connection()
    cur = conn.cursor(cursor_factory=RealDictCursor)
    cur.execute(
        '''
        Update dept.students
        set name = Coalesce(%s,name),
        email = coalesce(%s,email),
        phone = coalesce(%s,phone)
        where studid = %s 
        Returning studid, name;''',(name,email,phone,studid)
    )

    update_student = cur.fetchone()
    conn.commit()
    conn.close()
    conn.close()

    return jsonify(update_student)

# Delete Method =============================================================================

# delete student by id
@app.route('/students/<int:studid>',methods=['DELETE'])

def dekete_student(studid):
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute(
        '''
        Delete from dept.students where studid = %s Returning studid''',(studid,)
    )
    deleted = cur.fetchone()
    conn.commit()
    conn.close()
    conn.close()

    if deleted is None:
        abort(404,description="Student not found")

    return jsonify({"message":f"student {studid} deleted successfully"})

if __name__ == '__main__':
    app.run(debug=True)




