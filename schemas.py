from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Departments(BaseModel):
    name: str


class ReadDepartments(BaseModel):
    name: str
    class Config:
        from_attributes = True


class Students(BaseModel):
    name: Optional[str]=None
    phone_no: Optional[str]=None


class ReadStudents(BaseModel):
    name: Optional[str]=None
    phone_no: Optional[str]=None
    class Config:
        from_attributes = True




class PutDepartmentsDepartmentId(BaseModel):
    department_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostDepartments(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostStudentsRecords(BaseModel):
    name: str = Field(..., max_length=100)
    phone_no: Optional[str]=None

    @field_validator('phone_no')
    def validate_phone_no(cls, value: Optional[str]):
        if value is None:
            if True:
                return value
            else:
                raise ValueError("Field 'phone_no' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^\+?[\d\s()-]{5,20}$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'phone_no' does not match regex pattern")
        return value

    class Config:
        from_attributes = True

