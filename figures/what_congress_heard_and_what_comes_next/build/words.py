"""Small helpers: tables and refusals."""
import csv
from io import StringIO


def need(ok, why):
    if not ok:
        raise ValueError(why)


def rows(data):
    return list(csv.DictReader(StringIO(data.decode("utf-8")), delimiter="\t", quoting=csv.QUOTE_NONE))
