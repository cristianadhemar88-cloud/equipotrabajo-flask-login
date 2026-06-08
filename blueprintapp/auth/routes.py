from flask import render_template
from flask import request
from flask import redirect
from flask import url_for
from flask import flash

from flask_login import login_user
from flask_login import logout_user
from flask_login import login_required

from blueprintapp.app import db

from blueprintapp.auth import auth

from blueprintapp.extensions import bcrypt

from blueprintapp.core.user_model import User

@auth.route("/register", methods=["GET","POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        existe = User.query.filter_by(
            username=username
        ).first()

        if existe:
            flash("Usuario existente")
            return redirect(
                url_for("auth.register")
            )

        password_hash = bcrypt.generate_password_hash(
            password
        ).decode("utf-8")

        nuevo = User(
            username=username,
            password=password_hash
        )

        db.session.add(nuevo)
        db.session.commit()

        return redirect(
            url_for("auth.login")
        )

    return render_template(
        "auth/register.html"
    )


@auth.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(
            username=username
        ).first()

        if user and bcrypt.check_password_hash(
            user.password,
            password
        ):

            login_user(user)

            return redirect("/")

        flash("Credenciales incorrectas")

    return render_template(
        "auth/login.html"
    )


@auth.route("/logout")
@login_required
def logout():

    logout_user()

    return redirect(
        url_for("auth.login")
    )

