"""Explicit annual-column adapter. No guessing of headers, units or classification."""
import csv
from pathlib import Path
import pandas as pd

def read_source(path, encoding, header_rows=1, delimiter=","):
    if type(header_rows) is not int or not 1 <= header_rows <= 5:
        raise ValueError("Specify 1-5 verified header rows")
    if delimiter not in (",", "\t", ";"):
        raise ValueError("Unsupported delimiter")
    with Path(path).open(encoding=encoding, newline="") as file:
        reader = csv.reader(file, delimiter=delimiter)
        headers = [next(reader, None) for _ in range(header_rows)]
        if any(h is None for h in headers):
            raise ValueError("Missing header rows")
        width = len(headers[0])
        if not width or any(len(h) != width for h in headers):
            raise ValueError("Unequal header widths")
        names = [" | ".join(row[i].strip() for row in headers) for i in range(width)]
        if any(not n.replace("|", "").strip() for n in names) or len(set(names)) != width:
            raise ValueError("Blank or duplicate headers; review explicit source mapping")
        rows = []
        for row in reader:
            if len(row) != width:
                raise ValueError("Unequal data row width; review original export")
            rows.append(row)
    return pd.DataFrame(rows, columns=names, dtype="string")

def reshape_annual(frame, id_columns, year_columns):
    if not id_columns or not year_columns:
        raise ValueError("Explicit identifier and annual columns required")
    if len(set(id_columns)) != len(id_columns) or set(id_columns) & set(year_columns):
        raise ValueError("Identifier and year columns must be distinct")
    if {"__year", "__value"} & set(frame.columns):
        raise ValueError("Reserved adapter column")
    if set(frame.columns) != set(id_columns) | set(year_columns):
        raise ValueError("Unmapped source column; do not silently discard data")
    years = [str(y) for y in year_columns.values()]
    if len(set(years)) != len(years) or any(not y.isdigit() or len(y) != 4 for y in years):
        raise ValueError("Require distinct four-digit annual column mappings")
    melted = frame.melt(id_vars=id_columns, value_vars=list(year_columns),
                        var_name="__year", value_name="__value")
    melted["__year"] = melted["__year"].map({k:str(v) for k,v in year_columns.items()})
    return melted
