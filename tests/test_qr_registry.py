import importlib.util
import pathlib
import subprocess
import sys
import tempfile

P = pathlib.Path(__file__).resolve().parents[1] / "skills/event-marketing-manager-agent/scripts/qr_registry.py"
spec = importlib.util.spec_from_file_location("qr_registry", P)
qr = importlib.util.module_from_spec(spec)
spec.loader.exec_module(qr)


def test_retired_slug_never_reused():
    reg = {"slugs": {}}
    a = qr.mint(reg, "City Meetup", "https://example.com/rsvp", "flyer", exists=True)
    qr.retire(reg, a)
    b = qr.mint(reg, "City Meetup", "https://example.com/rsvp2", "flyer", exists=True)
    assert a == "city-meetup" and b == "city-meetup-2"
    assert reg["slugs"][a]["status"] == "retired"


def test_refuses_without_live_page_or_relative_url():
    reg = {"slugs": {}}
    for kwargs in ({"exists": False}, {"exists": True}):
        try:
            qr.mint(reg, "x", "/rsvp", "flyer", **kwargs)
        except ValueError:
            continue
        raise AssertionError("should refuse")
    assert reg["slugs"] == {}


def test_retarget_live_only():
    reg = {"slugs": {}}
    s = qr.mint(reg, "x", "https://example.com/a", "badge", exists=True)
    qr.retarget(reg, s, "https://example.com/b")
    assert reg["slugs"][s]["target"].endswith("/b")
    qr.retire(reg, s)
    try:
        qr.retarget(reg, s, "https://example.com/c")
    except ValueError:
        return
    raise AssertionError("retired slug must not be retargeted")


# Found in the script sweep of 2 January 2027. Each of these failed before v0.5.3.
def cli(tmp, *args):
    r = subprocess.run([sys.executable, "-I", str(P), *args], capture_output=True, text=True, cwd=tmp, timeout=60)
    assert "Traceback" not in r.stderr, r.stderr
    return r.returncode, r.stdout, r.stderr


def test_a_registry_that_is_not_there_is_no_empty_list():
    with tempfile.TemporaryDirectory() as tmp:
        for args in (["export", "gone.json"], ["retire", "gone.json", "a"], ["retarget", "gone.json", "a", "https://example.com/"]):
            code, out, err = cli(tmp, *args)
            assert code == 1 and out == "" and "gone.json does not exist" in err, args
        code, out, err = cli(tmp, "mint", "new.json", "Menu", "https://example.com/", "door", "--exists")
        assert (code, out) == (0, "menu\n") and "new registry" in err, err
        code, out, err = cli(tmp, "mint", "new.json", "Menu", "https://example.com/", "door", "--exists")
        assert (code, out, err) == (0, "menu-2\n", "")
        assert cli(tmp, "export", "new.json")[1].count("\n") == 3 and len(list(pathlib.Path(tmp).iterdir())) == 1


def test_a_place_without_quotes_is_not_cut():
    with tempfile.TemporaryDirectory() as tmp:
        code, out, err = cli(tmp, "mint", "r.json", "menu", "https://example.com/", "front", "door", "--exists")
        assert code == 1 and out == "" and "quotes" in err and not list(pathlib.Path(tmp).iterdir())
        assert cli(tmp, "mint", "r.json", "--exists", "menu", "https://example.com/", "front door")[1] == "menu\n"


def test_a_broken_registry_is_one_line_and_stays_as_it_is():
    with tempfile.TemporaryDirectory() as tmp:
        for text in ("{", "[]", '{"slugs": []}'):
            p = pathlib.Path(tmp, "b.json")
            p.write_text(text)
            for args in (["export", "b.json"], ["mint", "b.json", "a", "https://example.com/", "x", "--exists"]):
                code, out, err = cli(tmp, *args)
                assert code == 1 and out == "" and "b.json is no registry" in err, (text, err)
            assert p.read_text() == text


def test_an_unknown_slug_is_named():
    with tempfile.TemporaryDirectory() as tmp:
        cli(tmp, "mint", "r.json", "menu", "https://example.com/", "door", "--exists")
        assert "no slug called nope" in cli(tmp, "retire", "r.json", "nope")[2]
