# Leave Management System

## Project Overview

The Leave Management System is a FastAPI-based backend application used to manage employees and their leave requests. It allows organizations to maintain employee records, apply for leaves, approve or reject leave requests, and generate various leave-related reports.

## Technologies Used

* Python 3.x
* FastAPI
* SQLAlchemy
* Pydantic
* SQLite / MySQL
* Uvicorn

## Features

### Employee Management

* Add Employee
* View All Employees
* Get Employee By ID
* Update Employee Details
* Delete Employee
* Search Employee By Name
* Search Employee By Department
* Pagination Support

### Leave Management

* Apply Leave
* View All Leave Requests
* View Leave Request By ID
* Update Leave Request
* Approve Leave Request
* Reject Leave Request
* Delete Leave Request
* View Employee Leave History
* Filter Leave Requests By Status
* Pagination Support

### Business Rules

* Employee must exist before applying for leave.
* End date cannot be before start date.
* Prevent overlapping leave requests.
* Approved leaves cannot be modified.
* Approved leaves cannot be deleted.

### SQL tasks

* Employees with the Highest Number of Leaves
* Department-wise Leave Count
* Pending Leave Requests
* Monthly Leave Report
* Employees Who Never Applied for Leave
* Employee Leave Ranking Using Window Functions

## Database Tables

### Employee

| Field       | Type    |
| ----------- | ------- |
| id          | Integer |
| name        | String  |
| email       | String  |
| department  | String  |
| designation | String  |

### LeaveRequest

| Field       | Type    |
| ----------- | ------- |
| id          | Integer |
| employee_id | Integer |
| leave_type  | String  |
| start_date  | Date    |
| end_date    | Date    |
| reason      | String  |
| status      | String  |

## API Endpoints

### Employee APIs

| Method | Endpoint                     | Description                   |
| ------ | ---------------------------- | ----------------------------- |
| POST   | /employees                   | Add Employee                  |
| GET    | /employees                   | View Employees                |
| GET    | /employees/{employee_id}     | Get Employee By ID            |
| PUT    | /employees/{employee_id}     | Update Employee               |
| DELETE | /employees/{employee_id}     | Delete Employee               |
| GET    | /employees/search/name       | Search Employee By Name       |
| GET    | /employees/search/department | Search Employee By Department |

### Leave APIs

| Method | Endpoint                        | Description             |
| ------ | ------------------------------- | ----------------------- |
| POST   | /leaves                         | Apply Leave             |
| GET    | /leaves                         | View Leave Requests     |
| GET    | /leaves/{leave_id}              | Get Leave Request By ID |
| PUT    | /leaves/{leave_id}              | Update Leave Request    |
| PUT    | /leaves/{leave_id}/status       | Approve/Reject Leave    |
| DELETE | /leaves/{leave_id}              | Delete Leave Request    |
| GET    | /employees/{employee_id}/leaves | Employee Leave History  |
| GET    | /leaves/filter/status           | Filter Leaves By Status |

### SQL Tasks

| Method | Endpoint                        |
| ------ | ------------------------------- |
| GET    | /reports/highest-leaves         |
| GET    | /reports/department-wise-leaves |
| GET    | /reports/pending-leaves         |
| GET    | /reports/monthly-leave-report   |
| GET    | /reports/employees-no-leaves    |
| GET    | /reports/employee-leave-rank    |

## Installation

1. Clone the repository

```bash
git clone <repository_url>
```

2. Create a virtual environment

```bash
python -m venv .venv
```

3. Activate virtual environment

```bash
.venv\Scripts\activate
```

4. Install dependencies

```bash
pip install -r requirements.txt
```

5. Configure database connection in `.env`

```env
DATABASE_URL=sqlite:///leave_management.db
```

6. Run the application

```bash
uvicorn app.main:app --reload
```

