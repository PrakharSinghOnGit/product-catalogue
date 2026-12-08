#!/usr/bin/env python3
"""Rebuild index.html from products.json: python3 build.py"""
import json, pathlib
here = pathlib.Path(__file__).parent
data = json.dumps(json.load(open(here/"products.json")), ensure_ascii=False).replace("</", "<\\/")
(here/"index.html").write_text((here/"template.html").read_text().replace("__DATA__", data))
print("wrote index.html")
