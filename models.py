from datetime import date

from sqlalchemy import ForeignKey, String, Date
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Group(Base):
    __tablename__ = "groups"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    students: Mapped[list["Student"]] = relationship(
        back_populates="group", passive_deletes=True
    )

    def __repr__(self):
        return f"{self.id}: {self.name}"


class Student(Base):
    __tablename__ = "students"

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    group_id: Mapped[int] = mapped_column(ForeignKey("groups.id", ondelete="CASCADE"))
    group: Mapped["Group"] = relationship(back_populates="students")
    grades: Mapped[list["Grade"]] = relationship(
        back_populates="student", passive_deletes=True
    )

    def __repr__(self):
        return (
            f"{self.id}: {self.first_name} {self.last_name}, group_id={self.group_id}"
        )


class Teacher(Base):
    __tablename__ = "teachers"

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    subjects: Mapped[list["Subject"]] = relationship(
        back_populates="teacher", passive_deletes=True
    )

    def __repr__(self):
        return f"{self.id}: {self.first_name} {self.last_name}"


class Subject(Base):
    __tablename__ = "subjects"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    teacher_id: Mapped[int] = mapped_column(
        ForeignKey("teachers.id", ondelete="CASCADE")
    )

    teacher: Mapped["Teacher"] = relationship(back_populates="subjects")
    grades: Mapped[list["Grade"]] = relationship(
        back_populates="subject", passive_deletes=True
    )

    def __repr__(self):
        return f"{self.id}: {self.name}, teacher_id={self.teacher_id}"


class Grade(Base):
    __tablename__ = "grades"

    id: Mapped[int] = mapped_column(primary_key=True)
    student_id: Mapped[int] = mapped_column(
        ForeignKey("students.id", ondelete="CASCADE")
    )
    subject_id: Mapped[int] = mapped_column(
        ForeignKey("subjects.id", ondelete="CASCADE")
    )

    student: Mapped["Student"] = relationship(back_populates="grades")
    subject: Mapped["Subject"] = relationship(back_populates="grades")

    grade_date: Mapped[date] = mapped_column(Date, nullable=False)
    value: Mapped[int] = mapped_column(nullable=False)

    def __repr__(self):
        return (
            f"{self.id}: student_id={self.student_id}, "
            f"subject_id={self.subject_id}, "
            f"value={self.value}, date={self.grade_date}"
        )
