import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "event-marketing-manager-agent"
SCRIPT = SKILL / "scripts" / "countdown.py"
BASE = ["--date", "2027-05-20", "--guests", "60"]


def run(*args, cwd=None):
    r = subprocess.run([sys.executable, "-I", str(SCRIPT), *args], capture_output=True, text=True, timeout=60, cwd=cwd)
    assert "Traceback" not in r.stderr, r.stderr
    return r


def signups(text, today="2027-05-06", raw=None):
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp, "s.csv")
        p.write_bytes(raw if raw is not None else text.encode("utf-8"))
        return run(*BASE, "--today", today, "--signups", str(p))


def test_bad_input_stops_with_a_message():
    for text in ("", "when,email\n2027-05-01,a\n", "date\n1 May\n"):
        r = signups(text)
        assert r.returncode == 2 and r.stderr.startswith("countdown:"), text
    assert signups("", raw=b"\xff\xfe\x00").returncode == 2
    for args in (["--date", "20 May", "--guests", "60"], ["--date", "2027-05-20", "--guests", "0"], BASE + ["--show", "60"],
                 BASE + ["--curve", "0.9,0.5,1"], BASE + ["--minimum", "90"], BASE + ["--signups", "none.csv"]):
        assert run(*args).returncode == 2, args


def test_no_signups_yet_and_one_row():
    r = signups("date\n")
    assert r.returncode == 1 and "0 sign-ups" in r.stdout and "UNDER YOUR MINIMUM" in r.stdout
    assert "1 sign-ups now" in signups("date\n2027-05-01\n").stdout


def test_double_cancelled_future_and_quoted_rows():
    r = signups('Date,Email,Status,note\n2027-05-01,a,yes,"paid 1,234.50, ""cash"""\n2027-05-02,A,yes,\n2027-05-02,b,Cancelled,\n'
                "2027-05-09,c,yes,\n2027-05-03,,yes,\n2027-05-03,,yes,\n")
    assert "3 sign-ups now" in r.stdout
    assert "1 cancelled; 1 signed up twice, counted once; 1 dated after today" in r.stdout


def test_go_and_too_early():
    assert "GO." in signups("date\n" + "2027-05-01\n" * 60).stdout
    assert "Too early" in signups("date\n2027-04-01\n", today="2027-04-10").stdout


def test_no_office_task_falls_on_a_weekend_and_late_ones_are_marked():
    for month in range(1, 10):
        r = run("--date", f"2027-{month:02d}-17", "--guests", "150", "--today", "2026-11-01")
        rows = [ln for ln in r.stdout.splitlines() if ln[5:8] in ("Sat", "Sun")]
        assert all("At the door" in ln or "Reminder" in ln for ln in rows), rows
    assert "LATE" in run(*BASE, "--today", "2027-05-10").stdout


def test_calendar_file_is_valid_and_never_overwritten():
    with tempfile.TemporaryDirectory() as tmp:
        assert run(*BASE, "--today", "2027-03-01", "--ics", "t.ics", cwd=tmp).returncode == 0
        raw = pathlib.Path(tmp, "t.ics").read_bytes()
        assert raw.count(b"BEGIN:VEVENT") == raw.count(b"END:VEVENT") > 15
        assert all(len(ln) <= 75 for ln in raw.split(b"\r\n"))
        r = run(*BASE, "--today", "2027-03-01", "--ics", "t.ics", cwd=tmp)
        assert r.returncode == 2 and "exists already" in r.stderr
        assert pathlib.Path(tmp, "t.ics").read_bytes() == raw


def test_shown_runs_are_real():
    text = (SKILL / "references" / "worked-example.md").read_text(encoding="utf-8")
    ex = str(ROOT / "examples" / "signups.csv")
    assert run(*BASE, "--today", "2027-04-02").stdout.strip() in text
    for day in ("2027-05-06", "2027-05-13"):
        out = run(*BASE, "--today", day, "--signups", ex).stdout.strip()
        assert out in text and out in (ROOT / "README.md").read_text(encoding="utf-8"), day


# Found in the script sweep of 2 January 2027. Each of these failed before v0.5.3.
def test_a_calendar_file_is_never_left_out_without_a_word():
    with tempfile.TemporaryDirectory() as tmp:
        pathlib.Path(tmp, "s.csv").write_text("date\n2027-05-01\n")
        r = run(*BASE, "--today", "2027-05-06", "--signups", "s.csv", "--ics", "t.ics", cwd=tmp)
        assert r.returncode == 2 and "--ics" in r.stderr and not pathlib.Path(tmp, "t.ics").exists()


def test_start_by_is_never_past_and_is_the_day_in_the_list():
    r = run("--date", "2027-05-20", "--guests", "10", "--today", "2027-05-05").stdout
    assert "Start today." in r and "Start by" not in r, r
    r = run("--date", "2027-05-22", "--guests", "10", "--today", "2027-03-05").stdout
    assert "Start by 30 Apr." in r and "Fri 30 Apr  Invite by hand" in r, r


def test_a_status_that_may_be_a_no_is_named():
    r = signups("date,status\n2027-05-01,going\n2027-05-01,Declined\n2027-05-02,waitlist\n2027-05-02,Waitlist\n")
    assert "4 sign-ups now" in r.stdout and "Counted as coming: declined 1, waitlist 2." in r.stdout, r.stdout
    assert "Counted as coming" not in signups("date,status\n2027-05-01,Yes\n2027-05-01,\n2027-05-01,cancelled\n").stdout
