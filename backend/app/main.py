from typing import Annotated

from fastapi import FastAPI, HTTPException, Query

app = FastAPI(
    title="AttendSure API",
    description="Backend API for the AttendSure attendance management system.",
    version="0.1.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AttendSure",
        "status": "Running",
        "version": app.version
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AttendSure Backend"
    }


@app.get("/attendance/percentage")
def calculate_attendance(
    attended: Annotated[int, Query(ge=0)],
    total: Annotated[int, Query(gt=0)]
):
    if attended > total:
        raise HTTPException(
            status_code=400,
            detail="Attended lectures cannot exceed total lectures."
        )

    missed = total - attended
    percentage = (attended / total) * 100

    return {
        "attended": attended,
        "total": total,
        "missed": missed,
        "percentage": round(percentage, 2)
    }

@app.get("/attendance/eligibility")
def check_eligibility(
    attended: Annotated[int, Query(ge=0)],
    total: Annotated[int, Query(gt=0)],
    required_percentage: Annotated[int, Query(ge=1, le=100)] = 80
):
    # Validate that attended classes do not exceed total classes
    if attended > total:
        raise HTTPException(
            status_code=400,
            detail="Attended classes cannot exceed total classes."
        )

    # Calculate attendance percentage
    attendance_percentage = (attended / total) * 100

    # Check eligibility
    eligible = (
        attended * 100 >= total * required_percentage
    )

    return {
        "attended": attended,
        "total": total,
        "percentage": round(attendance_percentage, 2),
        "required_percentage": required_percentage,
        "eligible": eligible,
        "message": (
            "Student is eligible."
            if eligible
            else "Student is not eligible."
        )
    }