import pydantic
from pydantic import BaseModel, ValidationError
print(pydantic.VERSION)

# validation without pydantic 

class User:
    def __init__(self,id:int,name:str="john Doe"):
        if not isinstance(id,int):
            raise TypeError(f"Expected id to be an int but got {type(id).__name__}")
        
        if not isinstance(name,str):
            raise TypeError(f"Expected name to be a int but got {type(name).__name__}")
        
        self.id=id
        self.name=name
    
try:
    User(2)
except TypeError as e:
    print(e)
