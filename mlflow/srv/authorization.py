import logging
from typing import Union
import os

from flask import Response, request, abort
from werkzeug.datastructures import Authorization
from mlflow.server import auth
from flaat import BaseFlaat
from flaat import get_access_token_info
import ast


_logger = logging.getLogger(__name__)
flaat = BaseFlaat()
truster_ops = os.getenv("FLAAT_TRUSTED_OP_LIST", "")
truster_ops = ast.literal_eval(truster_ops)
flaat.set_trusted_OP_list(truster_ops)


def authenticate_request() -> Union[Authorization, Response]:
    """Authenticate the request using basic auth."""
    auth_header = request.headers.get("Authorization")
    if auth_header is None:
        return abort(401, "Authorization header is missing")
    method, data = auth_header.split(" ", 1)
    if method.lower() == "basic":
        return basic_auth(data)
    if method.lower() == "bearer":
        return bearer_auth(data)
    abort(401, "Authorization header is invalid")


def basic_auth(token) -> Union[Authorization, Response]:
    """Authenticate the request using basic auth."""
    username = request.authorization.username
    password = request.authorization.password
    if auth.store.authenticate_user(username, password):
        return request.authorization
    abort(401, "Not registered username or invalid password")


def bearer_auth(token) -> Union[Authorization, Response]:
    """Authenticate the request using bearer auth."""
    username = _get_user_email(token)  # Use email is username
    if username is None:
        abort(401, "Email not found in token scope")
    return Authorization("basic", {"username": username})


def _get_user_email(access_token):
    at_info = get_access_token_info(access_token)
    if at_info is None:
        abort(401, "Invalid token")
    issuer = at_info.issuer
    user_info = flaat.get_user_infos_from_access_token(access_token, issuer)
    if user_info is None:
        abort(401, "Rejected token")
    if not user_info.user_info["email_verified"]:
        abort(401, "Email not verified by identity provider")
    return user_info["email"]
