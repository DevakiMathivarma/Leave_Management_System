from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Employee
from app.schema.schema import (EmployeeCreate,EmployeeUpdate,EmployeeResponse)

router = APIRouter(
    tags=["Employees"]
)


# add employee
@router.post("/employees", response_model=EmployeeResponse)
def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):

    existing_employee = db.query(Employee).filter(Employee.email == employee.email).first()

    if existing_employee:
        raise HTTPException(
            status_code=400,
            detail="Employee email already exists"
        )

    new_employee = Employee(
        name=employee.name,
        email=employee.email,
        department=employee.department,
        designation=employee.designation
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


# view all employees
@router.get("/employees", response_model=list[EmployeeResponse])
def view_all_employees(skip: int = 0,limit: int = 10,db: Session = Depends(get_db)):

    employees = (db.query(Employee).offset(skip).limit(limit)
        .all()
    )

    if employees:
        return employees

    raise HTTPException(
        status_code=404,
        detail="No employee records found"
    )


# get employee by id
@router.get("/employees/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int,db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if employee:
        return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


# update employee
@router.put("/employees/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, employee_data: EmployeeUpdate, db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    if employee_data.email:

        existing_employee = db.query(Employee).filter(
            Employee.email == employee_data.email,
            Employee.id != employee_id
        ).first()

        if existing_employee:
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

    update_data = employee_data.model_dump(
        # model dump -->converts a Pydantic model into a Python dictionary
        exclude_unset=True
        # Only include the fields that the user actually sent in the request,All other fields remain unchanged.
    )

    for key, value in update_data.items():
        setattr(employee, key, value)
        # from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Employee
from app.schema.schema import (EmployeeCreate,EmployeeUpdate,EmployeeResponse)

router = APIRouter(
    tags=["Employees"]
)


# add employee
@router.post("/employees", response_model=EmployeeResponse)
def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):

    existing_employee = db.query(Employee).filter(Employee.email == employee.email).first()

    if existing_employee:
        raise HTTPException(
            status_code=400,
            detail="Employee email already exists"
        )

    new_employee = Employee(
        name=employee.name,
        email=employee.email,
        department=employee.department,
        designation=employee.designation
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


# view all employees
@router.get("/employees", response_model=list[EmployeeResponse])
def view_all_employees(skip: int = 0,limit: int = 10,db: Session = Depends(get_db)):

    employees = (db.query(Employee).offset(skip).limit(limit)
        .all()
    )

    if employees:
        return employees

    raise HTTPException(
        status_code=404,
        detail="No employee records found"
    )


# get employee by id
@router.get("/employees/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int,db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if employee:
        return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


# update employee
@router.put("/employees/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, employee_data: EmployeeUpdate, db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    if employee_data.email:

        existing_employee = db.query(Employee).filter(
            Employee.email == employee_data.email,
            Employee.id != employee_id
        ).first()

        if existing_employee:
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

    update_data = employee_data.model_dump(
        # model dump -->converts a Pydantic model into a Python dictionary
        exclude_unset=True
        # Only include the fields that the user actually sent in the request,All other fields remain unchanged.
    )

    for key, value in update_data.items():
        setattr(employee, key, value)
        # from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Employee
from app.schema.schema import (EmployeeCreate,EmployeeUpdate,EmployeeResponse)

router = APIRouter(
    tags=["Employees"]
)


# add employee
@router.post("/employees", response_model=EmployeeResponse)
def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):

    existing_employee = db.query(Employee).filter(Employee.email == employee.email).first()

    if existing_employee:
        raise HTTPException(
            status_code=400,
            detail="Employee email already exists"
        )

    new_employee = Employee(
        name=employee.name,
        email=employee.email,
        department=employee.department,
        designation=employee.designation
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


# view all employees
@router.get("/employees", response_model=list[EmployeeResponse])
def view_all_employees(skip: int = 0,limit: int = 10,db: Session = Depends(get_db)):

    employees = (db.query(Employee).offset(skip).limit(limit)
        .all()
    )

    if employees:
        return employees

    raise HTTPException(
        status_code=404,
        detail="No employee records found"
    )


# get employee by id
@router.get("/employees/{employee_id}", response_model=EmployeeResponse)
def get_employee(employee_id: int,db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if employee:
        return employee

    raise HTTPException(
        status_code=404,
        detail="Employee not found"
    )


# update employee
@router.put("/employees/{employee_id}", response_model=EmployeeResponse)
def update_employee(employee_id: int, employee_data: EmployeeUpdate, db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    if employee_data.email:

        existing_employee = db.query(Employee).filter(
            Employee.email == employee_data.email,
            Employee.id != employee_id
        ).first()

        if existing_employee:
            raise HTTPException(
                status_code=400,
                detail="Email already exists"
            )

    update_data = employee_data.model_dump(
        # model dump -->converts a Pydantic model into a Python dictionary
        exclude_unset=True
        # Only include the fields that the user actually sent in the request,All other fields remain unchanged.
    )

    for key, value in update_data.items():
        setattr(employee, key, value)
        # setattr(object, attribute_name, value)
        # setattr() is a built-in Python function used to set or update an object's attribute dynamically
        # Instead of writing:employee.department = "HR" we can write:setattr(employee, "department", "HR")

    db.commit()
    db.refresh(employee)

    return employee


# delete employee
@router.delete("/employees/{employee_id}")
def delete_employee(employee_id: int,db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    db.delete(employee)
    db.commit()

    return {
        "message": "Employee deleted successfully"
    }


# search employee by name
@router.get("/employees/search/name")
def search_employee_by_name(name: str, db: Session = Depends(get_db)):

    employees = db.query(Employee).filter(Employee.name.ilike(f"%{name}%")).all()

    if employees:
        return employees

    raise HTTPException(
        status_code=404,
        detail="No employees found"
    )


# search employee by department
@router.get("/employees/search/department")
def search_employee_by_department(department: str,db: Session = Depends(get_db)):

    employees = db.query(Employee).filter(Employee.department.ilike( f"%{department}%")
    ).all()

    if employees:
        return employees

    raise HTTPException(
        status_code=404,
        detail="No employees found"
    )
