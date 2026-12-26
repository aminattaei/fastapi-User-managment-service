from fastapi import APIRouter
from fastapi import FastAPI, Depends, HTTPException,status
from sqlalchemy.orm import  Session
from sqlalchemy import or_
from sqlalchemy.exc import IntegrityError
from typing import List

from app.core.database import get_db
from app.schemas.users import UserUpdateSchema,UserCreateSchema,UserResponseSchema
from app.models import UserModel

from app.messages import Messages

router = APIRouter(prefix="/users",tags=["users"])



# Create User
@router.post(
    "/create/",
    response_model=UserResponseSchema,
    status_code=status.HTTP_201_CREATED
)
def create_user(user: UserCreateSchema, db: Session = Depends(get_db)):

    # Check duplicate email
    email_exists = db.query(UserModel.id).filter(
        UserModel.email == user.email
    ).first()

    if email_exists:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=Messages.email_already_exists
        )

    # Check duplicate phone number
    phone_exists = db.query(UserModel.id).filter(
        UserModel.phone_number == user.phone_number
    ).first()

    if phone_exists:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=Messages.phonenumber_already_exists
        )

    db_user = UserModel(
        first_name=user.first_name,
        last_name=user.last_name,
        email=user.email,
        phone_number=user.phone_number
    )

    db.add(db_user)

    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()

        if getattr(exc.orig, "sqlstate", None) == "23505":
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail=Messages.phonenumber_already_exists
            ) from exc

        raise

    db.refresh(db_user)

    return db_user


# Read All Users
@router.get(
    "/retrieve_all/",
    status_code=status.HTTP_200_OK,
    response_model=List[UserResponseSchema]
    )
def get_users(db: Session = Depends(get_db)):
    return db.query(UserModel).all()


# Read Single User
@router.get(
        "/user/{user_id}",
        response_model=UserResponseSchema,
        status_code=status.HTTP_200_OK
    )
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.patch(
    "/{user_id}",
    response_model=UserResponseSchema,
    status_code=status.HTTP_200_OK
)
def update_user(
    user_id: int,
    user_data: UserUpdateSchema,
    db: Session = Depends(get_db)
):
    user = db.query(UserModel).filter(
        UserModel.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=Messages.user_not_found
        )

    update_data = user_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(user, field, value)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Duplicate value"
        )

    db.refresh(user)

    return user


# Delete User
@router.delete(
    "/remove/{user_id}",
    status_code=status.HTTP_200_OK
    )
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    db.delete(user)
    db.commit()
    return {"message": "User deleted"}

