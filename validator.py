"""Input validation (WHITELIST): only allowed characters and lengths are accepted.

Detection (blacklist) looks for bad input; validation (whitelist) allows only
good input. That makes it the stricter and safer approach.
"""
import re

import config

_USER_RE = re.compile(rf"^[{config.USERNAME_ALLOWED}]{{{config.USERNAME_MIN},{config.USERNAME_MAX}}}$")
_PASS_RE = re.compile(rf"^[{config.PASSWORD_ALLOWED}]{{{config.PASSWORD_MIN},{config.PASSWORD_MAX}}}$")


def validate_username(username: str):
    if not username:
        return "Username is empty"
    if not _USER_RE.match(username):
        return (f"Invalid username: only letters, numbers and _ are allowed "
                f"({config.USERNAME_MIN}-{config.USERNAME_MAX} characters)")
    return None


def validate_password(password: str):
    if not password:
        return "Password is empty"
    if not _PASS_RE.match(password):
        return (f"Invalid password: {config.PASSWORD_MIN}-{config.PASSWORD_MAX} characters, "
                "quotes / spaces / semicolons are not allowed")
    return None


def validate_input(username: str, password: str) -> list:
    """Returns a list of errors (empty list = input is valid)."""
    errors = [validate_username(username), validate_password(password)]
    return [e for e in errors if e]
