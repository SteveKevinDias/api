from fastapi import FastAPI
from pydantic import BaseModel  # Data validation

app = FastAPI()

user_db = {
    1:{"name":"Sudhanshu","age":30},
    2:{"name":"Amrendra","age":25},
    3:{"name":"Mustafa","age":28}
}

#here we mention those variable datatypes whose value we want to update?delete?send
class User(BaseModel):
    name:str
    age:int


@app.put("/user_db/data/v1/update/{user_id}") # in route we have to put user id
def user_update(user_id:int,user:User): #New data coming from pydantic class
    if user_id in user_db:
        user_db[user_id] = user.dict() #.dict() converts pydantic model into normal python dictionary
        print(user_db)
        return f"User updated successfully user: {user_db[user_id]}"
    else:
        return "User not found"
    


@app.delete("/user_db/data/v1/delete/{user_id}")    
def delete_user(user_id:int):
    if user_id in user_db:
        del user_db[user_id]
        return "User deleted successfully"
    else:
        return "User not found"