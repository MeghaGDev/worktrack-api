from sqlalchemy import String, Text, Boolean, ForeignKey
from sqlalchemy.orm import DeclarativeBase,Mapped,mapped_column

class Base(DeclarativeBase):
    pass

class Task(Base):
    __tablename__ = "tasks"

    id:Mapped[int] = mapped_column(
        primary_key = True,
        index= True
    )
    title:Mapped[str]= mapped_column(
        String(200),
        nullable = False
    )

    description : Mapped[str |None] = mapped_column(
        Text,
        nullable = True
    )
    is_completed: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )
    owner_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False,
        index=True
    )
