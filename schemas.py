from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[int]=None
    first_name: Optional[str]=None
    age: Optional[int]=None
    bio: Optional[str]=None
    search_prefs_json: Optional[str]=None


class ReadProfiles(BaseModel):
    user_id: Optional[int]=None
    first_name: Optional[str]=None
    age: Optional[int]=None
    bio: Optional[str]=None
    search_prefs_json: Optional[str]=None
    class Config:
        from_attributes = True


class Swipes(BaseModel):
    swiper_id: Optional[int]=None
    swiped_id: Optional[int]=None
    direction: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadSwipes(BaseModel):
    swiper_id: Optional[int]=None
    swiped_id: Optional[int]=None
    direction: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Matches(BaseModel):
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    status: Optional[str]=None
    matched_at_dt: Optional[Any]=None


class ReadMatches(BaseModel):
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    status: Optional[str]=None
    matched_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    match_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    sent_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    match_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    sent_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProfiles(BaseModel):
    user_id: Optional[int]=None
    first_name: Optional[str]=None
    age: Optional[int]=None
    bio: Optional[str]=None
    search_prefs_json: Optional[str]=None

    class Config:
        from_attributes = True



class PostSwipes(BaseModel):
    swiper_id: Optional[int]=None
    swiped_id: Optional[int]=None
    direction: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    match_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    sent_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: int = Field(...)
    match_id: Optional[int]=None
    sender_id: Optional[int]=None
    content: Optional[str]=None
    sent_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMatches(BaseModel):
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    status: Optional[str]=None
    matched_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMatchesId(BaseModel):
    id: int = Field(...)
    user1_id: Optional[int]=None
    user2_id: Optional[int]=None
    status: Optional[str]=None
    matched_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    is_verified: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSwipesId(BaseModel):
    id: int = Field(...)
    swiper_id: Optional[int]=None
    swiped_id: Optional[int]=None
    direction: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    first_name: Optional[str]=None
    age: Optional[int]=None
    bio: Optional[str]=None
    search_prefs_json: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMatchesIdQueryParams(BaseModel):
    """Query parameter validation for get_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSwipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_swipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSwipesIdQueryParams(BaseModel):
    """Query parameter validation for get_swipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMatchesIdQueryParams(BaseModel):
    """Query parameter validation for delete_matches_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
