from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                return None
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            return None


async def get_leads_id(db: Session, id: int):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    leads_one = query.first()

    leads_one = (
        (leads_one.to_dict() if hasattr(leads_one, "to_dict") else vars(leads_one))
        if leads_one
        else leads_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_one": leads_one},
    }
    return res


async def put_leads_id(db: Session, raw_data: schemas.PutLeadsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    email: str = raw_data.email
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone: str = raw_data.phone

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))
    leads_edited_record = query.first()

    if leads_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "phone": phone,
            "status": status,
            "owner_id": owner_id,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
        }.items():
            setattr(leads_edited_record, key, value)

        db.commit()
        db.refresh(leads_edited_record)

        leads_edited_record = (
            leads_edited_record.to_dict()
            if hasattr(leads_edited_record, "to_dict")
            else vars(leads_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_edited_record": leads_edited_record},
    }
    return res


async def delete_leads_id(db: Session, id: int):

    query = db.query(models.Leads)
    query = query.filter(and_(models.Leads.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        leads_deleted = record_to_delete.to_dict()
    else:
        leads_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_deleted": leads_deleted},
    }
    return res


async def post_leads(db: Session, raw_data: schemas.PostLeads):
    owner_id: int = raw_data.owner_id
    email: str = raw_data.email
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    phone: str = raw_data.phone

    record_to_be_added = {
        "email": email,
        "phone": phone,
        "status": status,
        "owner_id": owner_id,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
    }
    new_leads = models.Leads(**record_to_be_added)
    db.add(new_leads)
    db.commit()
    db.refresh(new_leads)
    leads_inserted_record = new_leads.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_inserted_record": leads_inserted_record},
    }
    return res


async def post_activities(db: Session, raw_data: schemas.PostActivities):
    owner_id: int = raw_data.owner_id
    type: str = raw_data.type
    subject: str = raw_data.subject
    is_completed: int = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)
    opportunity_id: int = raw_data.opportunity_id

    record_to_be_added = {
        "type": type,
        "subject": subject,
        "owner_id": owner_id,
        "created_at": created_at,
        "is_completed": is_completed,
        "opportunity_id": opportunity_id,
    }
    new_activities = models.Activities(**record_to_be_added)
    db.add(new_activities)
    db.commit()
    db.refresh(new_activities)
    activities_inserted_record = new_activities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_inserted_record": activities_inserted_record},
    }
    return res


async def put_activities_id(db: Session, raw_data: schemas.PutActivitiesId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    type: str = raw_data.type
    subject: str = raw_data.subject
    is_completed: int = raw_data.is_completed
    created_at: str = convert_to_datetime(raw_data.created_at)
    opportunity_id: int = raw_data.opportunity_id

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))
    activities_edited_record = query.first()

    if activities_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "subject": subject,
            "owner_id": owner_id,
            "created_at": created_at,
            "is_completed": is_completed,
            "opportunity_id": opportunity_id,
        }.items():
            setattr(activities_edited_record, key, value)

        db.commit()
        db.refresh(activities_edited_record)

        activities_edited_record = (
            activities_edited_record.to_dict()
            if hasattr(activities_edited_record, "to_dict")
            else vars(activities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_edited_record": activities_edited_record},
    }
    return res


async def get_accounts_id(db: Session, id: int):

    query = db.query(models.Accounts)
    query = query.filter(and_(models.Accounts.id == id))

    accounts_one = query.first()

    accounts_one = (
        (
            accounts_one.to_dict()
            if hasattr(accounts_one, "to_dict")
            else vars(accounts_one)
        )
        if accounts_one
        else accounts_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_one": accounts_one},
    }
    return res


async def put_accounts_id(db: Session, raw_data: schemas.PutAccountsId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    website: str = raw_data.website
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Accounts)
    query = query.filter(and_(models.Accounts.id == id))
    accounts_edited_record = query.first()

    if accounts_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "website": website,
            "owner_id": owner_id,
            "created_at": created_at,
            "updated_at": updated_at,
        }.items():
            setattr(accounts_edited_record, key, value)

        db.commit()
        db.refresh(accounts_edited_record)

        accounts_edited_record = (
            accounts_edited_record.to_dict()
            if hasattr(accounts_edited_record, "to_dict")
            else vars(accounts_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_edited_record": accounts_edited_record},
    }
    return res


async def delete_accounts_id(db: Session, id: int):

    query = db.query(models.Accounts)
    query = query.filter(and_(models.Accounts.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        accounts_deleted = record_to_delete.to_dict()
    else:
        accounts_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_deleted": accounts_deleted},
    }
    return res


async def post_accounts(db: Session, raw_data: schemas.PostAccounts):
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)
    website: str = raw_data.website
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    record_to_be_added = {
        "name": name,
        "status": status,
        "website": website,
        "owner_id": owner_id,
        "created_at": created_at,
        "updated_at": updated_at,
    }
    new_accounts = models.Accounts(**record_to_be_added)
    db.add(new_accounts)
    db.commit()
    db.refresh(new_accounts)
    accounts_inserted_record = new_accounts.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_inserted_record": accounts_inserted_record},
    }
    return res


async def post_opportunities(db: Session, raw_data: schemas.PostOpportunities):
    owner_id: int = raw_data.owner_id
    account_id: int = raw_data.account_id
    name: str = raw_data.name
    stage: str = raw_data.stage
    amount: float = raw_data.amount
    expected_close_date: datetime.date = convert_to_datetime(
        raw_data.expected_close_date
    )
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "name": name,
        "stage": stage,
        "amount": amount,
        "owner_id": owner_id,
        "account_id": account_id,
        "created_at": created_at,
        "expected_close_date": expected_close_date,
    }
    new_opportunities = models.Opportunities(**record_to_be_added)
    db.add(new_opportunities)
    db.commit()
    db.refresh(new_opportunities)
    opportunities_inserted_record = new_opportunities.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_inserted_record": opportunities_inserted_record},
    }
    return res


async def put_opportunities_id(db: Session, raw_data: schemas.PutOpportunitiesId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    account_id: int = raw_data.account_id
    name: str = raw_data.name
    stage: str = raw_data.stage
    amount: float = raw_data.amount
    expected_close_date: datetime.date = convert_to_datetime(
        raw_data.expected_close_date
    )
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.id == id))
    opportunities_edited_record = query.first()

    if opportunities_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "stage": stage,
            "amount": amount,
            "owner_id": owner_id,
            "account_id": account_id,
            "created_at": created_at,
            "expected_close_date": expected_close_date,
        }.items():
            setattr(opportunities_edited_record, key, value)

        db.commit()
        db.refresh(opportunities_edited_record)

        opportunities_edited_record = (
            opportunities_edited_record.to_dict()
            if hasattr(opportunities_edited_record, "to_dict")
            else vars(opportunities_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_edited_record": opportunities_edited_record},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: str = convert_to_datetime(raw_data.created_at)
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    is_active: int = raw_data.is_active
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_active": is_active,
            "last_name": last_name,
            "created_at": created_at,
            "first_name": first_name,
            "updated_at": updated_at,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_leads(db: Session):

    query = db.query(models.Leads)

    leads_all = query.all()
    leads_all = (
        [new_data.to_dict() for new_data in leads_all] if leads_all else leads_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"leads_all": leads_all},
    }
    return res


async def delete_opportunities_id(db: Session, id: int):

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        opportunities_deleted = record_to_delete.to_dict()
    else:
        opportunities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_deleted": opportunities_deleted},
    }
    return res


async def get_opportunities(db: Session):

    query = db.query(models.Opportunities)

    opportunities_all = query.all()
    opportunities_all = (
        [new_data.to_dict() for new_data in opportunities_all]
        if opportunities_all
        else opportunities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_all": opportunities_all},
    }
    return res


async def get_opportunities_id(db: Session, id: int):

    query = db.query(models.Opportunities)
    query = query.filter(and_(models.Opportunities.id == id))

    opportunities_one = query.first()

    opportunities_one = (
        (
            opportunities_one.to_dict()
            if hasattr(opportunities_one, "to_dict")
            else vars(opportunities_one)
        )
        if opportunities_one
        else opportunities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"opportunities_one": opportunities_one},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    activities_one = query.first()

    activities_one = (
        (
            activities_one.to_dict()
            if hasattr(activities_one, "to_dict")
            else vars(activities_one)
        )
        if activities_one
        else activities_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_one": activities_one},
    }
    return res


async def delete_activities_id(db: Session, id: int):

    query = db.query(models.Activities)
    query = query.filter(and_(models.Activities.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        activities_deleted = record_to_delete.to_dict()
    else:
        activities_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_deleted": activities_deleted},
    }
    return res


async def get_accounts(db: Session):

    query = db.query(models.Accounts)

    accounts_all = query.all()
    accounts_all = (
        [new_data.to_dict() for new_data in accounts_all]
        if accounts_all
        else accounts_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"accounts_all": accounts_all},
    }
    return res


async def get_activities(db: Session):

    query = db.query(models.Activities)

    activities_all = query.all()
    activities_all = (
        [new_data.to_dict() for new_data in activities_all]
        if activities_all
        else activities_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"activities_all": activities_all},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    created_at: str = convert_to_datetime(raw_data.created_at)
    first_name: str = raw_data.first_name
    last_name: str = raw_data.last_name
    is_active: int = raw_data.is_active
    updated_at: str = convert_to_datetime(raw_data.updated_at)

    # Encrypt Passwords
    key = """vwbxuGgu4Gm4ZBpbhLlx0dOIHwv2knD32ykAHvmmRTQ="""
    from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    import json
    import os
    from cryptography.hazmat.primitives import hashes
    from cryptography.hazmat.backends import default_backend
    import base64

    if key.strip().startswith("-----BEGIN"):
        salt = os.urandom(16)
        kdf = PBKDF2HMAC(
            algorithm=hashes.SHA256(),
            length=32,
            salt=salt,
            iterations=100000,
            backend=default_backend(),
        )
        key = base64.urlsafe_b64encode(kdf.derive(key.encode()))
    from cryptography.fernet import Fernet

    f = Fernet(key if isinstance(key, bytes) else key.encode())
    plaintext = password_hash
    if not isinstance(plaintext, str):
        plaintext = json.dumps(plaintext)
    encrpt_passwords = f.encrypt(plaintext.encode()).decode("utf-8")

    record_to_be_added = {
        "email": email,
        "is_active": is_active,
        "last_name": last_name,
        "created_at": created_at,
        "first_name": first_name,
        "updated_at": updated_at,
        "password_hash": encrpt_passwords,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res
