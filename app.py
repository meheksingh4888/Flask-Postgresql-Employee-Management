from flask import Flask, render_template, request, redirect
import psycopg2

app = Flask(__name__)

conn = psycopg2.connect(
    host="localhost",
    database="employee_management",
    user="postgres",
    password="root"
)

cur = conn.cursor()
# HOME PAGE
@app.route('/')
def home():

    cur.execute("""
SELECT
emp_id,
emp_name,
email,
salary
FROM employees
""")

    employees = cur.fetchall()

    return render_template(
        'index.html',
        employees=employees,
        total_employees=total_employees,
        total_departments=total_departments,
        avg_salary=avg_salary,
        max_salary=max_salary
    )
cur.execute("SELECT COUNT(*) FROM employees")
total_employees = cur.fetchone()[0]

cur.execute("SELECT COUNT(*) FROM departments")
total_departments = cur.fetchone()[0]

cur.execute("SELECT ROUND(AVG(salary),2) FROM employees")
avg_salary = cur.fetchone()[0]

cur.execute("SELECT MAX(salary) FROM employees")
max_salary = cur.fetchone()[0]


# ADD EMPLOYEE PAGE
@app.route('/add', methods=['GET', 'POST'])
def add_employee():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        salary = request.form['salary']
        dept_id = request.form['dept_id']

        cur.execute(
            """
            INSERT INTO employees
            (emp_name,email,salary,dept_id)
            VALUES (%s,%s,%s,%s)
            """,
            (name, email, salary, dept_id)
        )

        conn.commit()

        return redirect('/')

    return render_template('add_employee.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_employee(id):

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        salary = request.form['salary']

        cur.execute(
            """
            UPDATE employees
            SET emp_name=%s,
                email=%s,
                salary=%s
            WHERE emp_id=%s
            """,
            (name, email, salary, id)
        )

        conn.commit()

        return redirect('/')

    cur.execute(
        """
        SELECT emp_id,
               emp_name,
               email,
               salary
        FROM employees
        WHERE emp_id=%s
        """,
        (id,)
    )

    employee = cur.fetchone()

    return render_template(
        'edit_employee.html',
        employee=employee
    )
@app.route('/delete/<int:id>')
def delete_employee(id):

    cur.execute(
        """
        DELETE FROM employees
        WHERE emp_id=%s
        """,
        (id,)
    )

    conn.commit()

    return redirect('/')

if __name__ == "__main__":
    app.run(debug=True)

