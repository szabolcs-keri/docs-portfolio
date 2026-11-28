"""Executable checks for every behavioural claim in this documentation sample.

Run inside an environment where xmltodict 1.0.4 is installed:
    python -I examples/docs_check.py
Exit code 0 means every check passed.
"""
import io
import marshal
import subprocess
import sys
import inspect

import xmltodict

results = []


def check(cid, desc, fn):
    try:
        ok, detail = fn()
    except Exception as exc:  # a check that crashes is a failure
        ok, detail = False, f"crashed: {exc!r}"
    results.append((cid, desc, ok, detail))


def raises(exc_type, fn, msg_part=None):
    try:
        fn()
    except exc_type as exc:
        if msg_part is None or msg_part in str(exc):
            return True, f"{exc_type.__name__}: {exc}"
        return False, f"wrong message: {exc}"
    except Exception as exc:
        return False, f"other exception {exc!r}"
    return False, "no exception"


QUICK = """
<order id="42">
  <item sku="A1">Pen</item>
  <item sku="B2">Paper</item>
  <note>Deliver before noon</note>
</order>
"""

# --- README quickstart -----------------------------------------------------
def q1():
    d = xmltodict.parse(QUICK)
    got = (d["order"]["@id"], d["order"]["item"][0]["#text"], d["order"]["note"])
    return got == ("42", "Pen", "Deliver before noon"), repr(got)
check("R1", "Quickstart values", q1)

def q2():
    d = xmltodict.parse(QUICK)
    out = xmltodict.unparse(d, pretty=True)
    return out.startswith('<?xml version="1.0" encoding="utf-8"?>') and "<item sku=\"A1\">Pen</item>" in out, out.replace("\n", "\\n")[:160]
check("R2", "Quickstart unparse round trip (pretty)", q2)

def q3():
    one = xmltodict.parse("<order><item>Pen</item></order>")
    forced = xmltodict.parse("<order><item>Pen</item></order>", force_list=("item",))
    return one["order"]["item"] == "Pen" and forced["order"]["item"] == ["Pen"], f"{one} / {forced}"
check("R3", "Single element is scalar; force_list makes list", q3)

# --- installation ----------------------------------------------------------
check("I1", "Install check prints {'a': 'ok'}",
      lambda: (str(xmltodict.parse("<a>ok</a>")) == "{'a': 'ok'}", str(xmltodict.parse("<a>ok</a>"))))

# --- parse() reference / audit ---------------------------------------------
NS_XML = """
<root xmlns="http://defaultns.com/"
      xmlns:a="http://a.com/"
      xmlns:b="http://b.com/">
  <x>1</x>
  <a:y>2</a:y>
  <b:z>3</b:z>
</root>
"""
def a1():
    d = xmltodict.parse(NS_XML, process_namespaces=True)
    readme_expected = {'http://defaultns.com/:root': {
        'http://defaultns.com/:x': '1', 'http://a.com/:y': '2', 'http://b.com/:z': '3'}}
    root = d['http://defaultns.com/:root']
    return (d != readme_expected and root.get('@xmlns') ==
            {'': 'http://defaultns.com/', 'a': 'http://a.com/', 'b': 'http://b.com/'}), \
        f"README comparison -> {d == readme_expected}; @xmlns={root.get('@xmlns')}"
check("A1", "Audit #1: README namespace example compares False; @xmlns present", a1)

def a1b():
    ns = {'http://defaultns.com/': None, 'http://a.com/': 'ns_a'}
    d = xmltodict.parse(NS_XML, process_namespaces=True, namespaces=ns)
    root = d['root']
    return (root['x'] == '1' and root['ns_a:y'] == '2' and root['http://b.com/:z'] == '3'), repr(d)
check("A1b", "namespaces mapping: None drops URI, short prefix applied, unmapped kept", a1b)

def a3():
    code = ("import marshal,sys\n"
            "try:\n marshal.load(sys.stdin)\nexcept Exception as e:\n print(type(e).__name__)")
    r = subprocess.run([sys.executable, "-I", "-c", code], input=b"x", capture_output=True)
    out = r.stdout.decode().strip()
    return out in ("TypeError", "ValueError", "EOFError") and out != "", f"marshal.load(sys.stdin) -> {out}"
check("A3", "Audit #3: marshal.load(sys.stdin) (text stream) fails on Python 3", a3)

def cli():
    xml = b"<a><b>1</b><b>2</b></a>"
    r = subprocess.run([sys.executable, "-I", "-m", "xmltodict", "2"], input=xml, capture_output=True)
    stream = io.BytesIO(r.stdout)
    items = []
    while True:
        try:
            path, item = marshal.load(stream)
        except EOFError:
            break
        items.append(item)
    return items == ["1", "2"], f"rc={r.returncode} items={items}"
check("C1", "CLI `python -m xmltodict 2` + EOFError-terminated reader", cli)

def a4():
    return raises(ValueError, lambda: xmltodict.unparse({"a<b": "x"}), "not allowed")
check("A4", "Audit #4: unparse rejects unsafe element names", a4)

def a5():
    d = xmltodict.parse("<a><b>x</b></a>", force_cdata=True)
    return d == {'a': {'b': {'#text': 'x'}}}, repr(d)
check("A5", "Audit #5: force_cdata stores text under #text (no CDATA)", a5)

def a6():
    d = xmltodict.parse("<a><e>1</e></a>", force_list="server")
    return d == {'a': {'e': ['1']}}, f"force_list='server' on <e> -> {d}"
check("A6", "Audit #6: string force_list matches substrings", a6)

def a6b():
    seen = []
    def fl(path, key, value):
        seen.append([p[0] for p in path])
        return False
    xmltodict.parse("<a><b><c>1</c></b></a>", force_list=fl)
    return ['a', 'b'] in seen, f"paths seen: {seen}"
check("A6b", "Audit #6: callable force_list gets parent path", a6b)

def a7():
    def pp(path, key, value):
        return None if key == 'drop' else (key, value)
    d = xmltodict.parse("<a><drop>1</drop><keep>2</keep></a>", postprocessor=pp)
    return d == {'a': {'keep': '2'}}, repr(d)
check("A7", "Audit #7: postprocessor returning None drops item", a7)

def a8():
    out = xmltodict.unparse({"r": {"t": True, "f": False, "n": None, "b": b"caf\xc3\xa9", "e": []}},
                            full_document=False)
    return out == "<r><t>true</t><f>false</f><n></n><b>café</b></r>", out
check("A8", "Audit #8: bool/None/bytes conversion; empty list emits nothing", a8)

def a8b():
    def pre(key, value):
        return None if key == 'skip' else (key, value)
    out = xmltodict.unparse({"r": {"skip": "1", "k": "2"}}, preprocessor=pre, full_document=False)
    return out == "<r><k>2</k></r>", out
check("A8b", "Audit #8: unparse preprocessor returning None skips element", a8b)

check("A9a", "Audit #9: two roots", lambda: raises(ValueError, lambda: xmltodict.unparse({"a": "1", "b": "2"}), "exactly one root"))
check("A9b", "Audit #9: list root", lambda: raises(ValueError, lambda: xmltodict.unparse({"a": ["1", "2"]}), "multiple roots"))
check("A9c", "Audit #9: no root", lambda: raises(ValueError, lambda: xmltodict.unparse({}), "exactly one root"))
check("A9d", "Audit #9: comment with --", lambda: raises(ValueError, lambda: xmltodict.unparse({"a": {"#comment": "x--y"}}), "--"))
check("A9e", "Audit #9: bad bytes_errors", lambda: raises(ValueError, lambda: xmltodict.unparse({"a": "1"}, bytes_errors="nope"), "bytes_errors"))

def a10():
    got = []
    r = xmltodict.parse("<a><b>1</b><b>2</b></a>", item_depth=2,
                        item_callback=lambda p, i: got.append(i) or True)
    ok1 = r is None and got == ["1", "2"]
    ok2, d2 = raises(xmltodict.ParsingInterrupted,
                     lambda: xmltodict.parse("<a><b>1</b></a>", item_depth=2, item_callback=lambda p, i: False))
    return ok1 and ok2, f"return={r} items={got}; {d2}"
check("A10", "Audit #10: streaming returns None; false-ish callback raises ParsingInterrupted", a10)

check("A11", "Audit #11: entity declaration raises ValueError",
      lambda: raises(ValueError, lambda: xmltodict.parse('<!DOCTYPE a [<!ENTITY x "y">]><a>&x;</a>'), "entities are disabled"))

def a12():
    in_module = inspect.getsource(xmltodict).count("index_keys")
    in_doc = (xmltodict.parse.__doc__ or "").count("index_keys")
    return in_doc > 0 and in_module == in_doc, f"occurrences: module={in_module}, parse docstring={in_doc}"
check("A12", "Audit #12: index_keys appears only in the docstring", a12)

def a13():
    xml = ("<servers><server><name>host1</name><os>Linux</os><interfaces><interface>"
           "<name>em0</name><ip_address>10.0.0.1</ip_address></interface></interfaces></server></servers>")
    d = xmltodict.parse(xml, force_list=('interface',))
    return 'interfaces' in d['servers']['server'] and isinstance(d['servers']['server']['interfaces']['interface'], list), repr(d)
check("A13", "Audit #13: interfaces nested inside server (docstring example mis-nested)", a13)

def a14():
    out = xmltodict.unparse({'text': {'@color': 'red', '@stroke': '2', '#text': 'This is a test'}}, full_document=False)
    return out == '<text color="red" stroke="2">This is a test</text>', out
check("A14", "Audit #14: attributes emitted in insertion order", a14)

# --- reference extras ---------------------------------------------------
def g1():
    gen = (c for c in ["<a>", "<b>1</b>", "</a>"])
    ok_gen = xmltodict.parse(gen) == {'a': {'b': '1'}}
    ok_list, d = raises(Exception, lambda: xmltodict.parse(["<a>", "</a>"]))
    return ok_gen and ok_list, f"generator ok={ok_gen}; list -> {d}"
check("G1", "Generator input streams chunks; a list is not accepted as chunks", g1)

def g2():
    d = xmltodict.parse("<a>  x  </a>", strip_whitespace=False)
    return d == {'a': '  x  '}, repr(d)
check("G2", "strip_whitespace=False keeps whitespace", g2)

def g3():
    out = xmltodict.unparse({"a": None}, short_empty_elements=True, full_document=False)
    return out in ("<a/>", "<a />"), out
check("G3", "short_empty_elements writes a short empty tag", g3)

def g4():
    d = xmltodict.parse('<a x="1"><b>2</b></a>', xml_attribs=False)
    return d == {'a': {'b': '2'}}, repr(d)
check("G4", "xml_attribs=False drops attributes", g4)

def g5():
    d = xmltodict.parse("<a><!-- hi --><b>1</b></a>", process_comments=True)
    return d == {'a': {'#comment': 'hi', 'b': '1'}}, repr(d)
check("G5", "process_comments stores stripped comment under #comment", g5)

def g6():
    out = xmltodict.unparse({"line": {"points": [[1, 5]]}}, full_document=False, expand_iter="coord")
    return out == "<line><points><coord>1</coord><coord>5</coord></points></line>", out
check("G6", "expand_iter wraps nested iterable items", g6)

def g7():
    out = xmltodict.unparse({"a": {"@x": None}}, full_document=False)
    return out == '<a x=""></a>', out
check("G7", "None attribute becomes empty string", g7)

from xml.parsers.expat import ExpatError
check("G8", "Malformed XML raises ExpatError", lambda: raises(ExpatError, lambda: xmltodict.parse("<a><b></a>")))

def g9():
    from collections import OrderedDict
    d = xmltodict.parse("<a><b>1</b></a>", dict_constructor=OrderedDict)
    return isinstance(d, OrderedDict) and isinstance(d["a"], OrderedDict), type(d).__name__
check("G9", "dict_constructor controls the mapping type", g9)

passed = sum(1 for r in results if r[2])
for cid, desc, ok, detail in results:
    print(f"{'PASS' if ok else 'FAIL'} | {cid} | {desc} | {detail}")
print(f"\n{passed}/{len(results)} checks passed | xmltodict {getattr(xmltodict, '__version__', '1.0.4')} | Python {sys.version.split()[0]} | {sys.platform}")
sys.exit(0 if passed == len(results) else 1)
