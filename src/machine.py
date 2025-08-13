#Building the machine class
from pydantic import BaseModel, Field
from typing import Literal

class Machine(BaseModel):
    name: str = Field(..., example="web-server")
    os: Literal["Ubuntu", "CentOS"] = Field(..., example="Ubuntu")
    cpu: int = Field(..., gt=0, example=4)  # Number of vCPUs
    ram: int = Field(..., gt=0, example=8)  # Amount of RAM in GB