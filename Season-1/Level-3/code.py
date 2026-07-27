# Welcome to Secure Code Game Season-1/Level-3!
# You know how to play by now, good luck!
import os
from pathlib import Path
from flask import Flask, request
### Unrelated to the exercise -- Starts here -- Please ignore
app = Flask(__name__)
@app.route("/")
def source():
    TaxPayer('foo', 'bar').get_tax_form_attachment(request.args["input"])
    TaxPayer('foo', 'bar').get_prof_picture(request.args["input"])
### Unrelated to the exercise -- Ends here -- Please ignore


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
        base_dir = Path(os.path.dirname(os.path.abspath(__file__))).resolve()
        # defends against path traversal attacks: resolve the final,
        # symlink-free path and verify with is_relative_to() (an allow-list
        # check on where the file actually is) rather than trying to
        # block-list dangerous-looking input strings.
        candidate = (base_dir / path).resolve() if not os.path.isabs(path) else Path(path).resolve()
        if not (candidate == base_dir or candidate.is_relative_to(base_dir)):
            return None
        prof_picture_path = str(candidate)
        with open(prof_picture_path, 'rb') as pic:
            picture = bytearray(pic.read())
        # assume that image is returned on screen after this
        return prof_picture_path
    # returns the path of an attached tax form that every user should submit
    def get_tax_form_attachment(self, path=None):
        if not path:
            raise Exception("Error: Tax form is required for all users")
        base_dir = Path(os.path.dirname(os.path.abspath(__file__))).resolve()
        # defends against path traversal attacks: resolve the final,
        # symlink-free path and verify with is_relative_to() (an allow-list
        # check on where the file actually is) rather than trying to
        # block-list dangerous-looking input strings.
        candidate = (base_dir / path).resolve() if not os.path.isabs(path) else Path(path).resolve()
        if not (candidate == base_dir or candidate.is_relative_to(base_dir)):
            return None
        tax_form_path = str(candidate)
        with open(tax_form_path, 'rb') as form:
            tax_data = bytearray(form.read())
        # assume that tax data is returned on screen after this
        return tax_form_path
