import gc
import re
import typing as t
import uuid
import warnings
import weakref
from contextlib import nullcontext
from datetime import datetime
from datetime import timezone
from platform import python_implementation

import pytest
import werkzeug.serving
from markupsafe import Markup
from werkzeug.exceptions import BadRequest
from werkzeug.exceptions import Forbidden
from werkzeug.exceptions import NotFound
from werkzeug.http import parse_date
from werkzeug.routing import BuildError
from werkzeug.routing import RequestRedirect

import flask

def test_basic_json_dumps(app, client):
    from flask import json
    s = json.dumps({'a':1})
    assert s == '{"a": 1}'

def test_basic_json_dump(app, client):
    from flask import json
    tmpfile = "/tmp/junk_dump"
    with open(tmpfile, "w") as f:
        json.dump({'a':1}, f, indent=0)
        f.close()

    with open(tmpfile, "r") as f:
        s = f.read().replace('\n', '')
        assert s == '{"a": 1}'

def test_basic_json_load(app, client):
    from flask import json
    tmpfile = "/tmp/junk_load"
    with open(tmpfile, "w") as f:
        json.dump({'a':1}, f, indent=0)
        f.close()

    with open(tmpfile, "r") as f:
        s = json.load(f)
        assert s == {'a': 1}

def test_basic_json_loads(app, client):
    from flask import json
    s = json.loads('{"a": 1}')
    assert s == {'a': 1}

