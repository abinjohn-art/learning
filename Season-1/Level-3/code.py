# Welcome to Secure Code Game Season-1/Level-3!
# You know how to play by now, good luck!
import os
from flask import Flask, request
from werkzeug.utils import safe_join
### Unrelated to the exercise -- Starts here -- Please ignore
app = Flask(__name__)
@app.route("/")
def source():
    TaxPayer('foo', 'bar').get_tax_form_attachment(request.args["input"])
    TaxPayer('foo', 'bar').get_prof_picture(request.args["input"])
### Unrelated to the exercise -- Ends here -- Please ignore


def _safe_resolved_path(base_dir, path):
    # Uses werkzeug's safe_join, a well-known, audited helper that joins a
    # trusted base directory with an untrusted, user-supplied path component
    # and returns None if the result would escape base_dir. This is an
    # allow-list style check (verify the result is where we expect) backed
    # by a widely-used, security-reviewed library function, rather than a
    # custom block-list or ad-hoc path check.
    if not path:
        return None
    if os.path.isabs(path):
        # If the caller already supplied a full absolute path, only accept
        # it when it is itself located inside base_dir; convert it to a
        # base_dir-relative component first so it can go through safe_join.
        try:
            relative = os.path.relpath(path, base_dir)
        except ValueError:
            return None
        if relative == os.pardir or relative.startswith(os.pardir + os.sep):
            return None
        path = relative
    return safe_join(base_dir, path)


class TaxPayer:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.prof_picture = None
        self.tax_form_attachment = None
    # returns the path of an optional profile picture that users can set
    def get_prof_picture(self, path=None):
        # setting a profile picture is optional
        if not path:
            return None
        base_dir = os.path.dirname(os.path.abspath(__file__))
        prof_picture_path = _safe_resolved_path(base_dir, path)
        if prof_picture_path is None:
            return None
        with open(prof_picture_path, 'rb') as pic:
            picture = bytearray(pic.read())
        # assume that image is returned on screen after this
        return prof_picture_path
    # returns the path of an attached tax form that every user should submit
    def get_tax_form_attachment(self, path=None):
        if not path:
            raise Exception("Error: Tax form is required for all users")
        base_dir = os.path.dirname(os.path.abspath(__file__))
        tax_form_path = _safe_resolved_path(base_dir, path)
        if tax_form_path is None:
            return None
        with open(tax_form_path, 'rb') as form:
            tax_data = bytearray(form.read())
        # assume that tax data is returned on screen after this
        return tax_form_path
