from sqlalchemy import (
    String,
    Numeric,
    CheckConstraint
)
from sqlalchemy.orm import Mapped, mapped_column
from database import Base
from decimal import Decimal


class Cost(Base):
    __tablename__ = "costs"

    __table_args__ = (
        CheckConstraint(
            "amount >= 0",
            name="ck_costs_amount_non_negative"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True,
    )

    description: Mapped[str] = mapped_column(String(255), nullable=False)
    amount: Mapped[Decimal] = mapped_column(Numeric(12,2), nullable=False)


    def __repr__(self):

        return (
            f"Cost(id={self.id!r}, "
            f"description={self.description!r}, "
            f"amount={self.amount!r})"
        )