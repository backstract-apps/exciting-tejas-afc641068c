from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_weight_kg: Optional[float]=None
    daily_calorie_target: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_weight_kg: Optional[float]=None
    daily_calorie_target: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    total_calories: Optional[int]=None
    instructions: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    total_calories: Optional[int]=None
    instructions: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[int]=None
    plan_name: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[int]=None
    plan_name: Optional[str]=None
    start_date_dt: Optional[datetime.date]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PlanMeals(BaseModel):
    meal_plan_id: int
    recipe_id: Optional[int]=None
    day_of_week: int
    meal_type: str


class ReadPlanMeals(BaseModel):
    meal_plan_id: int
    recipe_id: Optional[int]=None
    day_of_week: int
    meal_type: str
    class Config:
        from_attributes = True


class LogEntries(BaseModel):
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    log_date_dt: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    quantity_consumed: Optional[float]=None


class ReadLogEntries(BaseModel):
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    log_date_dt: Optional[datetime.date]=None
    meal_type: Optional[str]=None
    quantity_consumed: Optional[float]=None
    class Config:
        from_attributes = True




class PostRecipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    total_calories: Optional[int]=None
    instructions: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_weight_kg: Optional[Any]=None
    daily_calorie_target: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlanMeals(BaseModel):
    meal_plan_id: int = Field(...)
    recipe_id: Optional[int]=None
    day_of_week: int = Field(...)
    meal_type: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[int]=None
    plan_name: Optional[str]=None
    start_date_dt: Optional[Any]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    current_weight_kg: Optional[Any]=None
    daily_calorie_target: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    plan_name: Optional[str]=None
    start_date_dt: Optional[Any]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLogEntries(BaseModel):
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    log_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    quantity_consumed: Optional[Any]=None

    class Config:
        from_attributes = True



class PutLogEntriesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    recipe_id: Optional[int]=None
    log_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    quantity_consumed: Optional[Any]=None

    class Config:
        from_attributes = True



class PutPlanMealsMealPlanId(BaseModel):
    meal_plan_id: int = Field(...)
    recipe_id: Optional[int]=None
    day_of_week: int = Field(...)
    meal_type: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    title: Optional[str]=None
    total_calories: Optional[int]=None
    instructions: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPlanMealsMealPlanIdQueryParams(BaseModel):
    """Query parameter validation for get_plan_meals_meal_plan_id"""
    meal_plan_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class GetLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for get_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLogEntriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_log_entries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlanMealsMealPlanIdQueryParams(BaseModel):
    """Query parameter validation for delete_plan_meals_meal_plan_id"""
    meal_plan_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
