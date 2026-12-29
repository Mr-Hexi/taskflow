from sqlalchemy.exc import IntegrityError 
from sqlalchemy.orm import Session


from app.core.exceptions import ConflictError,NotFoundError
from app.core.security import hash_password
from app.modules.users.models import User
from app.modules.users.repository import UserRepository
from app.modules.users.schemas import UserCreate



class UserService:

    def __init__(self,db:Session)->None:
        self.db = db
        self.users = UserRepository(db)


    def register(self, data:UserCreate) -> User:
        email = data.email.lower()
        if self.users.get_by_email(email):
            raise ConflictError("Email already registered")

        user = User(
            email = email,
            first_name = data.first_name,
            last_name = data.last_name if data.last_name else None
        )

        try:
            self.users.add(user)
            self.db.commit()
        
        except IntegrityError as error:
            self.db.rollback()
            raise ConflictError("Email already registered") from error

        def get(self, user_id:int) -> User:
            user = self.users.get(user_id)
            if user is None:
                raise NotFoundError("User not found")
            return user