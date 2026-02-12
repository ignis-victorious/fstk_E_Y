#
#  Import LIBRARIES
from pydantic import BaseModel

#  Import FILES
#  _______________________
#


class Task(BaseModel):
    title: str
    completed: bool = False
