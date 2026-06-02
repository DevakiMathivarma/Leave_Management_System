from pydantic import BaseModel, EmailStr, field_validator, model_validator
from datetime import date


# employee base schema
class EmployeeBase(BaseModel):

    name: str

    email: EmailStr

    department: str

    designation: str


# employee create schema
class EmployeeCreate(EmployeeBase):
    pass


# employee update schema
class EmployeeUpdate(BaseModel):

    name: str | None = None

    email: EmailStr | None = None

    department: str | None = None

    designation: str | None = None


# employee response schema
class EmployeeResponse(EmployeeBase):

    id: int

    class Config:
        from_attributes = True


# leave base schema
class LeaveBase(BaseModel):

    employee_id: int

    leave_type: str

    start_date: date

    end_date: date

    reason: str

    @model_validator(mode="after")
    def validate_dates(self):

        if self.end_date < self.start_date:
            raise ValueError(
                "End date cannot be before start date"
            )

        return self


# apply leave schema
class LeaveCreate(LeaveBase):
    pass


# leave update schema
class LeaveUpdate(BaseModel):

    leave_type: str | None = None

    start_date: date | None = None

    end_date: date | None = None

    reason: str | None = None

    status: str | None = None

    @model_validator(mode="after")
    def validate_dates(self):

        if (
            self.start_date is not None
            and self.end_date is not None
            and self.end_date < self.start_date
        ):
            raise ValueError(
                "End date cannot be before start date"
            )

        return self


# approve reject schema
class LeaveStatusUpdate(BaseModel):

    status: str

    @field_validator("status")
    @classmethod
    def validate_status(cls, value):

        allowed_status = [
            "Pending",
            "Approved",
            "Rejected"
        ]

        if value not in allowed_status:
            raise ValueError(
                "Status must be Pending, Approved or Rejected"
            )

        return value


# leave response schema
class LeaveResponse(LeaveBase):

    id: int

    status: str

    class Config:
        from_attributes = True
        # Allow Pydantic to read data from SQLAlchemy model attributes