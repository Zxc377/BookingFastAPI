from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Enum, Date, ForeignKey, Text, DateTime
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import date, datetime




class RoomtypeChoise(str, PyEnum):
    стандарт = 'стандарт'
    семейный = 'семейный'
    одноместный = 'одноместный'
    люкс = 'люкс'


class StatusChoise(str, PyEnum):
    guest = 'guest'
    owner = 'owner'


class RoomStatusChoise(str, PyEnum):
    занят = 'занят'
    забронирован = 'забронирован'
    свободен = 'свободен'




class UserProfile(Base):
    __tablename__ = 'profile'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    username: Mapped[str] = mapped_column(String, unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    role: Mapped[StatusChoise] = mapped_column(Enum(StatusChoise), default=StatusChoise.guest)
    date_registered: Mapped[date] = mapped_column(Date, default=date.today)


    user_review: Mapped[List['Review']] = relationship(back_populates='user', cascade='all, delete-orphan')
    user_hotel: Mapped[List['Hotel']] = relationship(back_populates='user', cascade='all, delete-orphan')
    user_booking: Mapped[List['Booking']] = relationship(back_populates='user', cascade='all, delete-orphan')
    user_token: Mapped[List['RefreshToken']] = relationship(back_populates='token_user', cascade='all, delete-orphan')

class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    token_user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_token')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String(20))
    city_image: Mapped[str] = mapped_column(String)
    country: Mapped[str] = mapped_column(String)

    hotel_city: Mapped[List['Hotel']] = relationship(back_populates='city', cascade='all, delete-orphan')


class Service(Base):
    __tablename__ = 'service'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_name: Mapped[str] = mapped_column(String(64))
    service_image: Mapped[str] = mapped_column(String)

    hotel_service: Mapped[List['Hotel']] = relationship(back_populates='service', cascade='all, delete-orphan')


class Hotel(Base):
    __tablename__ = 'hotel'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    hotel_name: Mapped[str] = mapped_column(String(20))
    street: Mapped[str] = mapped_column(String)
    postal_code: Mapped[int] = mapped_column(Integer)
    hotel_stars: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    hotel_video: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    description: Mapped[str] = mapped_column(Text)
    hotel_image: Mapped[str] = mapped_column(String)

    city_id: Mapped[int] = mapped_column(ForeignKey('city.id'))
    service_id: Mapped[int] = mapped_column(ForeignKey('service.id'))
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))

    city: Mapped['City'] = relationship(back_populates='hotel_city')
    service: Mapped['Service'] = relationship(back_populates='hotel_service')
    user: Mapped['UserProfile'] = relationship(back_populates='user_hotel')

    room_hotel: Mapped[List['Room']] = relationship(back_populates='hotel', cascade='all, delete-orphan')
    hotel_booking: Mapped[List['Booking']] = relationship(back_populates='hotel', cascade='all, delete-orphan')


class Room(Base):
    __tablename__ = 'room'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room_number: Mapped[int] = mapped_column(Integer)
    room_type: Mapped[RoomtypeChoise] = mapped_column(Enum(RoomtypeChoise), default=RoomtypeChoise.стандарт)
    room_status: Mapped[RoomStatusChoise] = mapped_column(Enum(RoomStatusChoise), default=RoomStatusChoise.свободен)
    price: Mapped[int] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(Text)
    room_image: Mapped[str] = mapped_column(String)

    hotel: Mapped['Hotel'] = relationship(back_populates='room_hotel')
    room_booking: Mapped[List['Booking']] = relationship(back_populates='room', cascade='all, delete-orphan')


class Booking(Base):
    __tablename__ = 'booking'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))

    check_in: Mapped[date] = mapped_column(Date)
    check_out: Mapped[date] = mapped_column(Date)
    create_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    user: Mapped['UserProfile'] = relationship(back_populates='user_booking')
    hotel: Mapped['Hotel'] = relationship(back_populates='hotel_booking')
    room: Mapped['Room'] = relationship(back_populates='room_booking')


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('profile.id'))
    text: Mapped[str] = mapped_column(Text)
    stars: Mapped[int] = mapped_column(Integer)
    created_date: Mapped[date] = mapped_column(Date, default=date.today)

    user: Mapped['UserProfile'] = relationship(back_populates='user_review')
