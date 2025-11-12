from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_active: Optional[int]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[Any]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_active: Optional[int]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Accounts(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    website: Optional[str]=None
    updated_at: Optional[Any]=None


class ReadAccounts(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    website: Optional[str]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Leads(BaseModel):
    owner_id: Optional[int]=None
    email: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None


class ReadLeads(BaseModel):
    owner_id: Optional[int]=None
    email: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None
    class Config:
        from_attributes = True


class Activities(BaseModel):
    owner_id: Optional[int]=None
    type: Optional[str]=None
    subject: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None
    opportunity_id: Optional[int]=None


class ReadActivities(BaseModel):
    owner_id: Optional[int]=None
    type: Optional[str]=None
    subject: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None
    opportunity_id: Optional[int]=None
    class Config:
        from_attributes = True


class Opportunities(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    name: Optional[str]=None
    stage: Optional[str]=None
    amount: Optional[float]=None
    expected_close_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None


class ReadOpportunities(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    name: Optional[str]=None
    stage: Optional[str]=None
    amount: Optional[float]=None
    expected_close_date: Optional[datetime.date]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PutLeadsId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    email: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None

    class Config:
        from_attributes = True



class PostLeads(BaseModel):
    owner_id: Optional[int]=None
    email: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    phone: Optional[str]=None

    class Config:
        from_attributes = True



class PostActivities(BaseModel):
    owner_id: Optional[int]=None
    type: Optional[str]=None
    subject: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None
    opportunity_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    type: Optional[str]=None
    subject: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None
    opportunity_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutAccountsId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    website: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAccounts(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    website: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostOpportunities(BaseModel):
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    name: Optional[str]=None
    stage: Optional[str]=None
    amount: Optional[Any]=None
    expected_close_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutOpportunitiesId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    account_id: Optional[int]=None
    name: Optional[str]=None
    stage: Optional[str]=None
    amount: Optional[Any]=None
    expected_close_date: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    created_at: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_active: Optional[int]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None

    @field_validator('email')
    def validate_email(cls, value: Optional[str]):
        if value is None:
            if True:
                return value
            else:
                raise ValueError("Field 'email' cannot be None")
        # Ensure re is imported in the generated file
        pattern = r'''^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'''
        if isinstance(value, str) and not re.match(pattern, value):
            # Use repr() for the regex pattern in the error for clarity
            raise ValueError(f"Field 'email' does not match regex pattern")
        return value
    password_hash: Optional[str]=None
    created_at: Optional[str]=None
    first_name: Optional[str]=None
    last_name: Optional[str]=None
    is_active: Optional[int]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

