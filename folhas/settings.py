from dataclasses import dataclass

from prettyconf import config


@dataclass
class Student:
    name: str
    course: str
    student_id: str


def student():
    return Student(
        name=config("FOLHAS_NAME", default=""),
        course=config("FOLHAS_COURSE", default=""),
        student_id=config("FOLHAS_STUDENT_ID", default=""),
    )
