from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Employee, LeaveRequest
from app.schema.schema import (LeaveCreate,LeaveUpdate,LeaveStatusUpdate,LeaveResponse)

router = APIRouter(
    tags=["Leave Requests"]
)


# apply leave
@router.post("/leaves", response_model=LeaveResponse)
def apply_leave(leave: LeaveCreate,db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == leave.employee_id).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    overlapping_leave = db.query(LeaveRequest).filter(
        LeaveRequest.employee_id == leave.employee_id,
        LeaveRequest.start_date <= leave.end_date,
        LeaveRequest.end_date >= leave.start_date
    ).first()

    if overlapping_leave:
        raise HTTPException(
            status_code=400,
            detail="Overlapping leave request exists"
        )

    new_leave = LeaveRequest(
        employee_id=leave.employee_id,
        leave_type=leave.leave_type,
        start_date=leave.start_date,
        end_date=leave.end_date,
        reason=leave.reason
    )

    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)

    return new_leave


# view all leave requests
@router.get("/leaves", response_model=list[LeaveResponse])
def view_all_leaves(skip: int = 0,limit: int = 10,db: Session = Depends(get_db)):

    leaves = (
        db.query(LeaveRequest)
        .offset(skip)
        .limit(limit)
        .all()
    )

    if leaves:
        return leaves

    raise HTTPException(
        status_code=404,
        detail="No leave requests found"
    )


# get leave request by id
@router.get("/leaves/{leave_id}", response_model=LeaveResponse)
def get_leave(leave_id: int,db: Session = Depends(get_db)):

    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()

    if leave:
        return leave

    raise HTTPException(
        status_code=404,
        detail="Leave request not found"
    )

# update leave request
@router.put("/leaves/{leave_id}", response_model=LeaveResponse)
def update_leave(leave_id: int,leave_data: LeaveUpdate,db: Session = Depends(get_db)):

    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    if leave.status == "Approved":
        raise HTTPException(
            status_code=400,
            detail="Approved leave cannot be modified"
        )

    # getting new dates if provided, otherwise keeping the old dates
    new_start_date = (leave_data.start_date if leave_data.start_date is not None else leave.start_date)

    new_end_date = (leave_data.end_date if leave_data.end_date is not None else leave.end_date)

    # checking the  overlapping leaves
    overlapping_leave = db.query(LeaveRequest).filter(
        LeaveRequest.employee_id == leave.employee_id,
        LeaveRequest.id != leave_id,
        # Check all other leaves of this employee except the current leave being edited.
        LeaveRequest.start_date <= new_end_date,
        LeaveRequest.end_date >= new_start_date
    ).first()

    if overlapping_leave:
        raise HTTPException(
            status_code=400,
            detail="Overlapping leave request exists"
        )

    update_data = leave_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(leave, key, value)

    db.commit()
    db.refresh(leave)

    return leave


# approve or reject leave
@router.put("/leaves/{leave_id}/status",response_model=LeaveResponse)
def update_leave_status( leave_id: int,status_data: LeaveStatusUpdate,db: Session = Depends(get_db)):

    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    leave.status = status_data.status

    db.commit()
    db.refresh(leave)

    return leave


# employee leave history
@router.get("/employees/{employee_id}/leaves",response_model=list[LeaveResponse])
def employee_leave_history( employee_id: int,db: Session = Depends(get_db)):

    employee = db.query(Employee).filter(Employee.id == employee_id).first()

    if not employee:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    leaves = db.query(LeaveRequest).filter(LeaveRequest.employee_id == employee_id).all()

    if leaves:
        return leaves

    raise HTTPException(
        status_code=404,
        detail="No leave history found"
    )


# filter leaves by status
@router.get("/leaves/filter/status")
def filter_leaves_by_status(status: str,db: Session = Depends(get_db)):

    leaves = db.query(LeaveRequest).filter(LeaveRequest.status.ilike(status)).all()

    if leaves:
        return leaves

    raise HTTPException(
        status_code=404,
        detail="No leave requests found"
    )


# delete leave request
@router.delete("/leaves/{leave_id}")
def delete_leave( leave_id: int,db: Session = Depends(get_db)):

    leave = db.query(LeaveRequest).filter(LeaveRequest.id == leave_id).first()

    if not leave:
        raise HTTPException(
            status_code=404,
            detail="Leave request not found"
        )

    if leave.status == "Approved":
        raise HTTPException(
            status_code=400,
            detail="Approved leave cannot be deleted"
        )

    db.delete(leave)
    db.commit()

    return {
        "message": "Leave request deleted successfully"
    }