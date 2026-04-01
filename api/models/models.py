from models.base import *

class Models(BaseSQL):
  __tablename__ = "models"
  ##################
  id: Mapped[str] = mapped_column(
    String(50), primary_key=True
  )
  # text, embeddings
  type: Mapped[str] = mapped_column(
    String(50)
  )
  input_usd: Mapped[float] = mapped_column(
    Numeric(18, 8), server_default="0", onupdate=0
  )
  input_rub: Mapped[float] = mapped_column(
    Numeric(18, 8), server_default="0", onupdate=0
  )
  output_usd: Mapped[float] = mapped_column(
    Numeric(18, 8), server_default="0", onupdate=0
  )
  output_rub: Mapped[float] = mapped_column(
    Numeric(18, 8), server_default="0", onupdate=0
  )

class ModelsJSON(BaseModel):
  id: string
  type: string
  input_rub: float = 0
  output_rub: float = 0

  @field_serializer(
    'input_rub', 'output_rub'
  )
  def field_serializer(self, value: float):
    return round(value * 1_000_000, 2)