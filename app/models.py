from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class DemoRestaurant(Base):
    __tablename__ = "demo_restaurants"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120))
    dish: Mapped[str] = mapped_column(String(120))
    price: Mapped[float]
