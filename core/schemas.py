from pydantic import BaseModel, Field, field_validator, ConfigDict
from decimal import Decimal
import re

description_regex = r"^[A-Za-z][A-Za-z0-9 ]*$"

class BaseCostSchema(BaseModel):
    description : str = Field(..., description= "Enter description of Cost")
    amount : Decimal = Field(..., ge= 0, description="Amount must be greater than or equal to zero")

    @field_validator("description")
    def description_field(cls, value):
        if not re.fullmatch(description_regex, value):
            raise ValueError (f"{value} is not a valid description")
        return value
    
    
class CostCreateSchema(BaseCostSchema):
    pass

class CostResponseSchema(BaseCostSchema):
    model_config = ConfigDict(from_attributes=True)
    id : int = Field(..., description= " unique cost id")

class CostUpdateSchema(BaseCostSchema):
    pass

