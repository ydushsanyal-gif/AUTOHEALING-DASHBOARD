from datetime import datetime
from sqlalchemy import Boolean, DateTime, Float, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column
from database import Base


class Incident(Base):
    __tablename__ = "incidents"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    cloud: Mapped[str] = mapped_column(String(50), index=True)
    service: Mapped[str] = mapped_column(String(120), index=True)
    metric: Mapped[str] = mapped_column(String(120))
    severity: Mapped[str] = mapped_column(String(50))
    value: Mapped[float] = mapped_column(Float)
    threshold: Mapped[float] = mapped_column(Float)
    region: Mapped[str] = mapped_column(String(80), default="unknown")
    status: Mapped[str] = mapped_column(String(50), default="open")
    remediation_action: Mapped[str] = mapped_column(String(120), default="none")
    remediation_status: Mapped[str] = mapped_column(String(50), default="pending")
    remediation_message: Mapped[str] = mapped_column(Text, default="")
    was_cooled_down: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
