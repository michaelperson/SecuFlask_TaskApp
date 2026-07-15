from marshmallow import Schema, fields, validate


class RegisterSchema(Schema):
    email = fields.Email(required=True)
    password = fields.String(required=True, validate=validate.Length(min=8))
    # Le client ne peut pas choisir son rôle car le champ n'est pas déclaré.


class LoginSchema(Schema):
    email = fields.Email(required=True)
    password = fields.String(required=True)


class UserUpdateSchema(Schema):
    email = fields.Email(required=False)
    # Le champ role est absent pour empêcher une auto-promotion en admin.


class TaskCreateSchema(Schema):
    title = fields.String(required=True, validate=validate.Length(min=1, max=200))
    description = fields.String(required=False, allow_none=True)
    # owner_id vient du JWT et jamais du JSON envoyé par le client.


class TaskUpdateSchema(Schema):
    title = fields.String(required=False, validate=validate.Length(min=1, max=200))
    description = fields.String(required=False, allow_none=True)
    status = fields.String(
        required=False,
        validate=validate.OneOf(["todo", "doing", "done"]),
    )


class UserOutSchema(Schema):
    id = fields.Integer()
    email = fields.Email()
    role = fields.String()


class TaskOutSchema(Schema):
    id = fields.Integer()
    title = fields.String()
    description = fields.String(allow_none=True)
    status = fields.String()
    owner_id = fields.Integer()
    project_id = fields.Integer(allow_none=True)
