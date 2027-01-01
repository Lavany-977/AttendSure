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
    
    if attended > total:
        raise HTTPException(
            status_code=400,
            detail="Attended classes cannot exceed total classes."
        )

    
    attendance_percentage = (attended / total) * 100

    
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


@app.get("/attendance/recovery")
def calculate_recovery(
    attended: Annotated[int, Query(ge=0)],
    total: Annotated[int, Query(gt=0)],
    required_percentage: Annotated[int, Query(ge=1, le=100)] = 80
):
    
    if attended > total:
        raise HTTPException(
            status_code=400,
            detail="Attended classes cannot exceed total classes."
        )

    
    percentage = round((attended / total) * 100, 2)

    
    eligible = attended * 100 >= total * required_percentage

    if eligible:
        return {
            "attended": attended,
            "total": total,
            "percentage": percentage,
            "required_percentage": required_percentage,
            "eligible": True,
            "recovery_possible": True,
            "lectures_to_recover": 0,
            "message": "Attendance requirement already satisfied."
        }

    
    if required_percentage == 100:
        return {
            "attended": attended,
            "total": total,
            "percentage": percentage,
            "required_percentage": required_percentage,
            "eligible": False,
            "recovery_possible": False,
            "lectures_to_recover": None,
            "message": "Recovery to 100% attendance is mathematically impossible."
        }

    
    numerator = (required_percentage * total) - (100 * attended)
    denominator = 100 - required_percentage

    lectures_to_recover = (
        numerator + denominator - 1
    ) // denominator

    return {
        "attended": attended,
        "total": total,
        "percentage": percentage,
        "required_percentage": required_percentage,
        "eligible": False,
        "recovery_possible": True,
        "lectures_to_recover": lectures_to_recover,
        "message": (
            "Attend the next lecture to meet the requirement."
            if lectures_to_recover == 1
            else f"Attend the next {lectures_to_recover} consecutive lectures to meet the requirement."
        )
    }

@app.get("/attendance/max-absences")
def calculate_max_absences(
    attended: Annotated[int, Query(ge=0)],
    total: Annotated[int, Query(gt=0)],
    required_percentage: Annotated[int, Query(ge=1, le=100)] = 80
):
    
    if attended > total:
        raise HTTPException(
            status_code=400,
            detail="Attended classes cannot exceed total classes."
        )

    
    percentage = round((attended / total) * 100, 2)

    
    surplus = 100 * attended - required_percentage * total

    
    eligible = surplus >= 0

    
    max_absences = max(0, surplus // required_percentage)

    
    projected_percentage = round(
        (attended / (total + max_absences)) * 100, 2
    )

    
    if not eligible:
        message = "Your attendance is already below the required percentage."

    elif max_absences == 0:
        message = "You cannot miss the next lecture without falling below the requirement."

    elif max_absences == 1:
        message = "You can miss the next lecture and remain eligible."

    else:
        message = (
            f"You can miss the next {max_absences} consecutive lectures "
            "and remain eligible."
        )

    return {
        "attended": attended,
        "total": total,
        "percentage": percentage,
        "required_percentage": required_percentage,
        "eligible": eligible,
        "max_consecutive_absences": max_absences,
        "projected_percentage": projected_percentage,
        "message": message
    }