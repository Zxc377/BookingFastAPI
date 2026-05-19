from .views import UserProfileAdmin, HotelAdmin
from fastapi import FastAPI
from sqladmin import Admin
from myproject.database.db import engine



def setup_admin(store_app: FastAPI):
    admin = Admin(store_app, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(HotelAdmin)
