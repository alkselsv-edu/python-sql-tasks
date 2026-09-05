import psycopg
from psycopg.rows import namedtuple_row

from models import Course, Lesson


conn = psycopg.connect(
    host="127.0.0.1",
    port=5432,
    user="python_sql_user",
    password="python_sql_password",
    dbname="python_sql_db",
    row_factory=namedtuple_row,
)


def commit(conn):
    conn.commit()


def save_course(conn, course):
    with conn.cursor(row_factory=namedtuple_row) as cur:
        if course.id is None:
            cur.execute(
                "INSERT INTO courses (name, description) VALUES (%s, %s) RETURNING id;",
                (course.name, course.description),
            )
            course.id = cur.fetchone().id
        else:
            cur.execute(
                "UPDATE courses SET name = %s, description = %s WHERE id = %s;",
                (course.name, course.description, course.id),
            )
    return course.id


def find_course(conn, course_id):
    with conn.cursor(row_factory=namedtuple_row) as cur:
        cur.execute("SELECT * FROM courses WHERE id = %s;", (course_id,))
        result = cur.fetchone()
        if result:
            return Course(
                id=result.id,
                name=result.name,
                description=result.description,
            )
    return None


def get_all_courses(conn):
    courses = []
    with conn.cursor(row_factory=namedtuple_row) as cur:
        cur.execute("SELECT * FROM courses;")
        for row in cur.fetchall():
            courses.append(
                Course(id=row.id, name=row.name, description=row.description)
            )
    return courses


# BEGIN (write your solution here)

# END
