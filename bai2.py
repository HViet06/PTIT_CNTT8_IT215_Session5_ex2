"""
Phần 1: Phân tích lỗi

Test case 1:
- Dữ liệu gửi lên:
    student_id = "SV001"
    course_id = 1
- Kết quả hiện tại:
    API vẫn tạo thêm bản ghi đăng ký mới.
- Kết quả đúng mong muốn:
    API phải báo lỗi "Học viên đã đăng ký khóa học này".
- Lỗi phát hiện:
    Chưa kiểm tra xem học viên đã đăng ký khóa học đó hay chưa.

Test case 2:
- Dữ liệu gửi lên:
    student_id = "SV002"
    course_id = 1
- Kết quả hiện tại:
    API vẫn cho phép đăng ký thêm một lần nữa.
- Kết quả đúng mong muốn:
    API phải từ chối vì học viên đã đăng ký khóa học này.
- Lỗi phát hiện:
    Hệ thống cho phép tạo bản ghi đăng ký trùng, làm sai dữ liệu thống kê số lượng học viên trong khóa học.
"""
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]


class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int


@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):
    for item in enrollments:
        if (
            item["student_id"] == enrollment.student_id
            and item["course_id"] == enrollment.course_id
        ):
            raise HTTPException(
                status_code=400,
                detail="Học viên đã đăng ký khóa học này"
            )

    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }

    enrollments.append(new_enrollment)

    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }