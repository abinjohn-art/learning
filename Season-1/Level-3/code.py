# Welcome to Secure Code Game Season-1/Level-3!
# You know how to play by now, good luck!
import os
from flask import Flask, request
### Unrelated to the exercise -- Starts here -- Please ignore
app = Flask(__name__)
@app.route("/")
def source():
    TaxPayer('foo', 'bar').get_tax_form_attachment(request.args["input"])
    TaxPayer('foo', 'bar').get_prof_picture(request.args["input"])
### Unrelated to the exercise -- Ends here -- Please ignore


def _resolve_safe_path(base_dir, path):
    # Resolves the given path (absolute or relative) against base_dir and
    # verifies that the final, symlink-resolved path is actually contained
    # within base_dir. This is an allow-list style check (verify the result
    # is where we expect) rather than a block-list of forbidden prefixes,
    # which is easy to bypass (e.g. "sub/../../etc/passwd").
    if not path:
        return None
    if os.path.isabs(path):
        candidate = os.path.normpath(path)
    else:
        candidate = os.path.normpath(os.path.join(base_dir, path))
    candidate = os.path.realpath(candidate)
    base_dir_real = os.path.realpath(base_dir)
    if candidate == base_dir_real or candidate.startswith(base_dir_real + os.sep):
        return candidate
    return None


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
        # defends against path traversal attacks by resolving the final path
        # and verifying it is contained within base_dir (allow-list check)
        prof_picture_path = _resolve_safe_path(base_dir, path)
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
        # defends against path traversal attacks by resolving the final path
        # and verifying it is contained within base_dir (allow-list check)
        tax_form_path = _resolve_safe_path(base_dir, path)
        if tax_form_path is None:
            return None
        with open(tax_form_path, 'rb') as form:
            tax_data = bytearray(form.read())
        # assume that tax data is returned on screen after this
        return tax_form_path
