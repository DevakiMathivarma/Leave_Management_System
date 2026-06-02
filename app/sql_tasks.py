from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func, extract

from app.db import get_db
from app.models import Employee, LeaveRequest

router = APIRouter(
    tags=["SQL_Tasks"]
)

# 1)Find employees with the highest number of leaves.
@router.get("/reports/highest-leaves")
def employees_with_highest_leaves( db: Session = Depends(get_db)):

    employees = (
        db.query(
            Employee.id.label("employee_id"),
            Employee.name,
            func.count(LeaveRequest.id).label("leave_count")
        )
        .join(LeaveRequest)
        .group_by(
            Employee.id,
            Employee.name
        )
        .order_by(
            func.count(LeaveRequest.id).desc()
        )
        .all()
    )

    if not employees:
        raise HTTPException(
            status_code=404,
            detail="no leave records found"
        )

    return [
        {
            "employee_id": employee.employee_id,
            "name": employee.name,
            "leave_count": employee.leave_count
        }
        for employee in employees
    ]

# 2)Department-wise leave count.
@router.get("/reports/department-wise-leaves")
def department_wise_leave_count(db: Session = Depends(get_db)):

    departments = (
        db.query(
            Employee.department,
            func.count(LeaveRequest.id).label("leave_count")
        )
        .join(LeaveRequest)
        .group_by(
            Employee.department
        )
        .all()
    )

    if not departments:
        raise HTTPException(
            status_code=404,
            detail="no leave records found"
        )

    return [
        {
            "department": department.department,
            "leave_count": department.leave_count
        }
        for department in departments
    ]

# 3)List pending leave requests.
@router.get("/reports/pending-leaves")
def pending_leave_requests(db: Session = Depends(get_db)):

    leaves = (
        db.query(LeaveRequest).filter( LeaveRequest.status == "Pending")
        .all()
    )

    if not leaves:
        raise HTTPException(
            status_code=404,
            detail="no pending leave requests found"
        )

    return leaves

# 4)Monthly leave report.
@router.get("/reports/monthly-leave-report")
def monthly_leave_report(db: Session = Depends(get_db)):

    report = (
        db.query( extract("month",LeaveRequest.start_date ).label("month"),
            func.count(
                LeaveRequest.id
            ).label("leave_count")
        )
        .group_by("month")
        .order_by("month")
        .all()
    )

    if not report:
        raise HTTPException(
            status_code=404,
            detail="no leave records found"
        )

    return [
        {
            "month": row.month,
            "leave_count": row.leave_count
        }
        for row in report
    ]

# 5)Employees who have never applied for leave.
@router.get("/reports/employees-no-leaves")
def employees_with_no_leaves( db: Session = Depends(get_db)):

    employees = (
        db.query(Employee)
        .outerjoin(
            LeaveRequest,
            Employee.id == LeaveRequest.employee_id
        )
        .filter(
            LeaveRequest.id == None
        )
        .all()
    )

    if not employees:
        raise HTTPException(
            status_code=404,
            detail="all employees have leave records"
        )

    return employees

# 6)Rank employees based on leave count using Window Functions.
@router.get("/reports/employee-leave-rank")
def rank_employees_by_leave_count( db: Session = Depends(get_db)):

    employees = (
        db.query(
            Employee.id.label("employee_id"),
            Employee.name,
            func.count(LeaveRequest.id).label("leave_count"),
            func.rank().over(order_by=func.count(LeaveRequest.id ).desc() ).label("rank")
        )
        .join(LeaveRequest)
        .group_by(
            Employee.id,
            Employee.name
        )
        .all()
    )

    if not employees:
        raise HTTPException(
            status_code=404,
            detail="no leave records found"
        )

    return [
        {
            "employee_id": employee.employee_id,
            "name": employee.name,
            "leave_count": employee.leave_count,
            "rank": employee.rank
        }
        for employee in employees
    ]