

def student_data():

    try:
        student_id = int(input("please enter id :"))
        print("student id saved:",student_id)

    except Exception as e:
        print(e)

student_data()