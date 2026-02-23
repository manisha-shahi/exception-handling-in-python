import datetime
import json


def READ_logs(data):
    with open("firstlogs.txt","r") as file:
        file.read(data)

def write_logs(data):
    with open("firstlogs.txt","w") as file:
        file.write(data)

def data():
    first_name = None
    second_name= None

    try:
       first_name = int(input("please enter the first name :"))
       second_name = input("please enter the second name :")
       print(first_name == second_name) 
    

    except Exception as e:


            dictdata = {
                "error":str(e),
                "datetime":str(datetime.datetime.now()),
                "function_name":"data",
                "first_name":first_name,
                "second_name":second_name,
            }
            write_logs(json.dumps(dictdata))

data()