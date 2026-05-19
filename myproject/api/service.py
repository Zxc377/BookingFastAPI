from fastapi import HTTPException, Depends, APIRouter
from myproject.database.models import Service
from myproject.database.schema import ServiceSchema
from myproject.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


service_router = APIRouter(prefix="/service", tags=['service'])

async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@service_router.post('/', response_model=ServiceSchema)
async def create_service(service: ServiceSchema, db: Session = Depends(get_db)):
    service_db = ServiceSchema(**service.dict())
    db.add(service_db)
    db.commit()
    db.refresh(service_db)
    return service_db


@service_router.get('/', response_model=List[ServiceSchema])
async def list_service(db: Session = Depends(get_db)):
    return db.query(ServiceSchema).all()


@service_router.get('/{service_id}/', response_model=ServiceSchema)
async def detail_service(service_id: int, db: Session = Depends(get_db)):
    service = db.query(ServiceSchema).filter(ServiceSchema.id == service_id).first()
    if not service:
        raise HTTPException(detail="Мондай жок", status_code=400)
    return service


@service_router.put('/{service_id}/', response_model=dict)
async def update_service(service_id: int, service: ServiceSchema,
                          db: Session = Depends(get_db)):
    service_db = db.query(ServiceSchema).filter(Service.id == service_id).first()
    if not service_db:
        raise HTTPException(detail="Мондай жок Дейм", status_code=400)

    for service_key, service_value in service.dict().items():
        setattr(service_db, service_key, service_value)

        db.commit()
        db.refresh(service_db)
        return {'message': 'озгорулду'}


@service_router.delete('/{service_id}/', response_model=dict)
async def delete_service(service_id: int, db: Session = Depends(get_db)):
    service_db = db.query(ServiceSchema).filter(Service.id == service_id).first()
    if not service_db:
            raise HTTPException(detail="Мондай жок Дейм", status_code=400)

    db.delete(service_db)
    db.commit()
    return {'message': 'Удалено'}


