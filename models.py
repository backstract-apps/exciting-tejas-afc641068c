from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    current_weight_kg = Column(Float, primary_key=False )
    daily_calorie_target = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Recipes(Base):
    __tablename__ = 'recipes'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    title = Column(String, primary_key=False )
    total_calories = Column(Integer, primary_key=False )
    instructions = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class MealPlans(Base):
    __tablename__ = 'meal_plans'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    plan_name = Column(String, primary_key=False )
    start_date_dt = Column(Date, primary_key=False )
    is_active = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class PlanMeals(Base):
    __tablename__ = 'plan_meals'
    meal_plan_id = Column(Integer, primary_key=True )
    recipe_id = Column(Integer, primary_key=False )
    day_of_week = Column(Integer, primary_key=True )
    meal_type = Column(String, primary_key=True )


class LogEntries(Base):
    __tablename__ = 'log_entries'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    recipe_id = Column(Integer, primary_key=False )
    log_date_dt = Column(Date, primary_key=False )
    meal_type = Column(String, primary_key=False )
    quantity_consumed = Column(Float, primary_key=False )


