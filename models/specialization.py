from db import db

class Specialization(db.Model):
    __tablename__ = "specializations"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), unique=True, nullable=False)
    course_items = db.relationship("CourseItemModel", back_populates="specialization", lazy="select")
    