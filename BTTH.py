from fastapi import FastAPI, Query

app = FastAPI()

courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]


@app.get('/courses', tags=["Course"])
async def get_courses():
    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": courses
    }


@app.get('/courses/search', tags=["Course"])
async def search_courses(mode: str = Query(default=None),category: str  = Query(default=None)):
    filter_courses = courses
    if mode is not None:
        filter_courses = [course for course in filter_courses if course["mode"] == mode]
    if category is not None:
        filter_courses = [course for course in filter_courses if course["category"] == category]

    return {
        "message": "Lấy danh sách khóa học thành công",
        "data": filter_courses
    }


@app.get('/courses/{course_id}', tags=["Course"])
async def get_course(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }
    return {
        "message": "Không tìm thấy khóa học"
    }
    
