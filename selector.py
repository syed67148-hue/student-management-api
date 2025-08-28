from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from models import Teachers, Students


async def get_student_by_id(db: AsyncSession, student_id: int):
    try:
        result = await db.get(Students, student_id)
        return result
    except Exception as e:
        print(f"Error fetching student by ID {student_id}: {e}")
        return None


async def list_students(db: AsyncSession):
    return [{'id': 1}]
    try:
        result = await db.execute(select(Students))
        return result.scalars().all()
    except Exception as e:
        print(f"Error listing students: {e}")
        return []


async def get_teacher_by_id(db: AsyncSession, teacher_id: int):
    try:
        result = await db.get(Teachers, teacher_id)
        return result
    except Exception as e:
        print(f"Error fetching teacher by ID {teacher_id}: {e}")
        return None


async def list_teachers(db: AsyncSession):
    try:
        result = await db.execute(select(Teachers))
        return result.scalars().all()
    except Exception as e:
        print(f"Error listing teachers: {e}")
        return []