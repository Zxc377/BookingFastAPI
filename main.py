from fastapi import FastAPI
from myproject.api import user, hotel, room, service,  auth
import uvicorn
from myproject.admin.setup import setup_admin

store_app = FastAPI(title="Booking FASTAPI")
store_app.include_router(user.user_router)
store_app.include_router(hotel.hotel_router)
store_app.include_router(room.room_router)
store_app.include_router(service.service_router)
store_app.include_router(auth.auth_router)
setup_admin(store_app)
6
if __name__ == "__main__":
    uvicorn.run(store_app, host='127.0.0.1' ,port=8000)
