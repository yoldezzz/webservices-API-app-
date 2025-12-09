import uuid
from flask.views import MethodView
from flask_smorest import Blueprint, abort
from models.specialization import Specialization
from schemas import Specialization_Schema
from db import db


blp = Blueprint("specializations", __name__, description="Operations on specializations")

@blp.route("/specialization/<int:specialization_id>")
class SpecializationDetail(MethodView):
    @blp.response(200, Specialization_Schema)
    def get(self, specialization_id):
        specialization = Specialization.query.get(specialization_id)
        if not specialization:
            abort(404, message="Specialization not found.")
        return specialization

    @blp.response(200)
    def delete(self, specialization_id):
        specialization = Specialization.query.get(specialization_id)
        if not specialization:
            abort(404, message="Specialization not found.")
        db.session.delete(specialization)
        db.session.commit()
        return {"message": "Specialization deleted."}

@blp.route("/specialization")
class SpecializationList(MethodView):
    @blp.response(200, Specialization_Schema(many=True))
    def get(self):
        return Specialization.query.all()

    @blp.arguments(Specialization_Schema)
    @blp.response(201, Specialization_Schema)
    def post(self, specialization_data):
        # Check if specialization with same name already exists
        existing = Specialization.query.filter_by(name=specialization_data["name"]).first()
        if existing:
            abort(400, message="Specialization already exists.")

        specialization = Specialization(**specialization_data)
        db.session.add(specialization)
        db.session.commit()

        return specialization