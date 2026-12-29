"""
A repository is a class responsible for handling database operations related to a particular model.


"""

from sqlalchemy import select

from sqlalchemy.orm import Session


from app.modules.users.models import User

# UserRepository handles all database operations related to the User table.
class UserRepository:

    def __init__(self,db:Session):
        self.db = db


    def get(self,user_id:int) -> User | None:
        return self.db.get(User,user_id)

    def get_by_email(self,email:str) -> User | None:
            return self.db.scalar(select(User).where(User.email == email))


    def add(self,user:User) -> User:
         self.db.add(user)
         self.db.flush()
         return user
        