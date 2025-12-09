from marshmallow import Schema, fields


class PlainSpecialization_Schema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)


class PlainCourse_ItemSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    type = fields.Str(required=True)
    specialization_id = fields.Int(required=True)


class Course_ItemUpdateSchema(Schema):
    name = fields.Str()
    type = fields.Str()
    specialization_id = fields.Int()


class Course_ItemSchema(PlainCourse_ItemSchema):
    specialization = fields.Nested(PlainSpecialization_Schema, dump_only=True)


class Specialization_Schema(PlainSpecialization_Schema):
    course_items = fields.List(fields.Nested(PlainCourse_ItemSchema), dump_only=True)
   