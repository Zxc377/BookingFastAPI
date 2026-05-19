from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import StatusChoise
from datetime import date, datetime




class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    age: Optional[int]
    phone_number: Optional[str]



class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    status: StatusChoise
    date_registered: date
    role: Optional[str]


class UserLoginSchema(BaseModel):
    username: str
    password: str

class CitySchema(BaseModel):
    id: int
    city_name: str
    city_image: str
    country: str

class ServiceSchema(BaseModel):
    id: int
    service_name: str
    service_image: str


class RoomInputSchema(BaseModel):
    id: int
    room_type: str
    room_status: str
    price: int



class RoomOutSchema(BaseModel):
    room_number: int
    room_type: str
    room_status: str
    price: int
    description: str
    hotel: str



class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    price: int
    street: str
    hotel_stars: int
    created_date: datetime


class HotelInputSchema(BaseModel):
    hotel_name: str
    street: str
    postal_code: int
    hotel_stars: int
    room_hotel: str
    price: int
    description: str
    hotel_video: Optional[str]


class BookingSchema(BaseModel):
    check_in: date
    check_out: date
    create_date: date


class Review(BaseModel):
    id: int
    user_id: int
    text: str
    stars: int
    created_date: date
