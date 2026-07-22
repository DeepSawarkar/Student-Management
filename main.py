from fastapi import FastAPI
import psycopg2
from pydantic import BaseModel
import os
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],      # Allowed origins
    allow_credentials=False,
    allow_methods=["*"],        # Allow all HTTP methods
    allow_headers=["*"],        # Allow all headers
)


connection=psycopg2.connect(os.getenv("DATABASE_URL"))
'''(
    host=os.getenv("HOST"),
    port=os.getenv("PORT"),
    database=os.getenv("DATABASE"),
    user=os.getenv("USER"),
    password=os.getenv("PASSWORD")
)'''
cursor=connection.cursor()
'''@app.get("/")
def home():
    return{
        "message":"welcome to fastapi"
    }


@app.get("/users")
def get_users():
    return {
    "message" :"This is User Data"
    }'''
# class based validation 
class Student(BaseModel):
    id:int = None
    name:str = None
    course:str = None

#Get all students 

@app.get("/students")
def get_students():
    cursor.execute("SELECT * FROM students")
    rows=cursor.fetchall()
    print(rows)
    result=[]
    for row in rows:
        result.append({
            "id":row[0],
            "name":row[1],
            "course":row[2]

        })
    return result

#get single student

@app.get("/students/{id}")
def get_single_student(id:int):
    cursor.execute("SELECT * FROM students WHERE id=%s",(id,))
    row=cursor.fetchone()
    return {
            "id":row[0],
            "name":row[1],
            "course":row[2]

        }

# create new student record 

@app.post("/students")
def create_student_record(student:Student):
    cursor.execute("INSERT INTO students VALUES (%s,%s,%s)",(student.id,student.name,student.course))
    connection.commit()
    return{
        "message":"student record created successfully"
    }


#Replace student Record

@app.put("/students/{id}")
def replace_student_record(id:int,student:Student):
    cursor.execute("UPDATE students SET id=%s,name=%s,course=%s WHERE id=%s",(student.id,student.name,student.course,id))
    
    connection.commit()
    
    return{
        "Message":"Student Record Created Successfully"
    }

@app.patch("/students/{id}")
def update_student_record(id:int,student:Student):
    if(student.id != None):
        cursor.execute("UPDATE students SET id=%s WHERE id=%s",(student.id,id))
        connection.commit()
    if(student.name!= None):
        cursor.execute("UPDATE students SET name=%s WHERE id=%s",(student.name,id))
        connection.commit()
    if(student.id != None):
        cursor.execute("UPDATE students SET course=%s WHERE id=%s",(student.course,id))
        connection.commit()
    
    
    return{

        "Message":"Student Record Updated Successfully"
    }

    # print(student.id)
    # print(student.name)
    # print(student.course)

# Delete Student Record 
@app.delete("/students/{id}")
def delete_student_database(id:int):
    cursor.execute("DELETE FROM students WHERE id=%s",(id,))
    connection.commit()

    return{
        "Message":"Student Record Deleted Successfully"
    }



