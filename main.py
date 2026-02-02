import psycopg2 as psg

class Databa:
    def __init__(self):
        self.conn = psg.connect(
            dbname = 'new_db',
            user = 'postgres',
            password = 9089,
            host = "localhost",
            port = 5432
        )
        self.cur = self.conn.cursor()
        self.create_tables()
        
    def create_tables(self):
        query1 = """
            CREATE TABLE IF NOT EXISTS students (
            student_id SERIAL PRIMARY KEY,
            name VARCHAR(128) NOT NULL,
            email VARCHAR(128) UNIQUE,
            phone VARCHAR(13),
            city VARCHAR(55)
            );
        """

        query2 = """
            CREATE TABLE IF NOT EXISTS applications (
                application_id SERIAL PRIMARY KEY,
                student_id INT NOT NULL,
                course VARCHAR(128) NOT NULL,
                marks INT CHECK (marks BETWEEN 0 AND 100),
                status VARCHAR(8) NOT NULL DEFAULT 'Pending',
                applied_date DATE,
                FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
            );
        """

        self.cur.execute(query1)
        self.cur.execute(query2)
        self.conn.commit()

    def add_student(self, name, email, phone, city):
        query ="""
            INSERT INTO students (name, email, phone, city)
            VALUES (%s, %s, %s, %s)
        """
        self.cur.execute(query, (name, email, phone, city))
        self.conn.commit()
        print(f"Student, {name} added successfully")

    def apply_for_admission(self, student_id, course, marks):
        self.cur.execute(
            """
            INSERT INTO applications (student_id, course, marks)
            VALUES (%s, %s, %s)
            """, (student_id, course, marks))
            
        self.conn.commit()
        print(f"Application for student_id: {student_id} is submitted.")

    def view_all_applications(self):
        self.cur.execute("""
                        SELECT a.application_id, s.name, a.course, a.marks, a.status, s.city FROM applications a JOIN students s ON a.student_id = s.student_id ORDER BY application_id;
                       """)
        return self.cur.fetchall()
    
    def update_status(self, application_id, status):
        self.cur.execute("""
                           UPDATE applications SET status = %s WHERE application_id = %s 
                        """, (status, application_id))
        self.conn.commit()
        print(f"Now --> Application id: {application_id}, status: {status}")

    def close(self):
        self.cur.close()
        self.conn.close()