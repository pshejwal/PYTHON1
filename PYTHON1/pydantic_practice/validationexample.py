
from pydantic import BaseModel, ValidationError

class User(BaseModel):
    id: int
    name: str
    is_active: bool = True #even its in string pydantic converts into True

# Creating object
user = User(id="101", name="sonal") #id is in string but it gets converted into integer

print(user.id)
print(user.is_active)

# Handling validation error
try:
    User(id="abc", name="Neha")
except ValidationError as e:
    print(e)

