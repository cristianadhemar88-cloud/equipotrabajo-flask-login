from flask import Blueprint

auth = Blueprint(
    "auth",
    __name__,
    url_prefix="/auth"
)

from blueprintapp.auth import routes