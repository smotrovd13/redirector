from models.base import *

class Transactions(BaseSQL):
  __tablename__ = "transactions"
  ##################
  # debit, credit
  type: Mapped[str] = mapped_column(
    String(50), index=True
  )
  amount: Mapped[float] = mapped_column(
    Numeric(18, 8), server_default="0"
  )
  details: Mapped[dict] = mapped_column(
    JSONB, nullable=True
  )
  user_id: Mapped[UUID] = mapped_column_fk(
    'users.id', index=True
  )
  ##################
  __table_args__ = (
    Index('ix_transactions_details_gin', details, postgresql_using='gin'),
  )