from typing import Annotated


from fastapi import APIRouter, Depends

from app.db.session import DbSession
from app.modules.users.schemas import UserCreate, UserRead
from app.modules.users.service import UserService


router = APIRouter(prefix="/users", tags= ['users'])



def get_user_service(db:DbSession)-> UserService:
    return UserService(db)


UserServiceDep = Annotated[UserService, Depends(get_user_service)]


@router.post("",response_model=UserRead,status_code=201)
def register(data: UserCreate, service:UserServiceDep):
    return service.register(data)


@router.get("/{user_id}",response_model=UserRead)
def get_user(user_id:int, service:UserServiceDep):
    return service.get(user_id)
