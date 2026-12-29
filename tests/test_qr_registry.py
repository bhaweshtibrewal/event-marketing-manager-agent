import importlib.util
import pathlib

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
