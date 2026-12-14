from datetime import datetime
from typing import Literal
from pydantic import BaseModel, ConfigDict, Field, IPvAnyAddress


class MachineInput(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(min_length=1, max_length=100)
    ip_address: IPvAnyAddress
    os_name: str = Field(min_length=1, max_length=100)
    status: Literal["online", "offline", "maintenance", "unknown"] = "unknown"


class Machine(MachineInput):
    id: int
    created_at: datetime
