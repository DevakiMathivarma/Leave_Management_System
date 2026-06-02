from sqlalchemy import Column, Integer, String, Date, ForeignKey
from sqlalchemy.orm import relationship

from app.db import Base


# employee table
class Employee(Base):

    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(100), nullable=False)

    email = Column(String(100), unique=True, nullable=False)

    department = Column(String(100), nullable=False)

    designation = Column(String(100), nullable=False)

    leaves = relationship(
        "LeaveRequest",
        back_populates="employee",
        cascade="all, delete"
    )


# leave request table
class LeaveRequest(Base):

    __tablename__ = "leave_requests"

    id = Column(Integer, primary_key=True, index=True)

    employee_id = Column(Integer,ForeignKey("employees.id"),nullable=False)

    leave_type = Column(String(50), nullable=False)

    start_date = Column(Date, nullable=False)

    end_date = Column(Date, nullable=False)

    reason = Column(String(255), nullable=False)

    status = Column(String(20),default="Pending",nullable=False)

    employee = relationship(
        "Employee",
        back_populates="leaves"
    )