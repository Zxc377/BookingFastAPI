from myproject.database.models import UserProfile, RefreshToken, City, Service, Hotel, Room, Booking, Review
from sqladmin import ModelView


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]


class HotelAdmin(ModelView, model=Hotel):
    column_list = [Hotel.hotel_image, Hotel.hotel_name]


