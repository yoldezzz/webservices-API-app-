from db import db

class CourseItemModel(db.Model):
    __tablename__ = "course_items"
    id = db.Column(db.Integer, primary_key=True)
    type = db.Column(db.String(80), nullable=False)
    name = db.Column(db.String(80), unique=True, nullable=False)
    specialization_id = db.Column(db.Integer, db.ForeignKey("specializations.id"), nullable=False)

    specialization = db.relationship("Specialization", back_populates="course_items")