import contextlib
import csv
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills/chief-product-officer-agent"
spec = importlib.util.spec_from_file_location("demand", ROOT / "scripts/demand.py")
dm = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dm)
HEAD = "idea,account,date,quote,file,kind,blocks,days,by_hand\n"
MAIL = "On Monday I gave up,\n> because the import is\n> “missing” here. It costs 1,234.50 a year.\n"


AT = chr(64)  # the lint refuses addresses, also invented ones


def run(rows, mail=MAIL, accounts=None, out=False, head=HEAD):
    with tempfile.TemporaryDirectory() as t:
        d = pathlib.Path(t)
        (d / "in").mkdir()
        if mail is not None:
            (d / "in/m.txt").write_text(mail)
        (d / "e.csv").write_bytes((head + rows).encode() if isinstance(rows, str) else rows)
        args = [str(d / "e.csv"), "--inbox", str(d / "in")]
        if accounts:
            (d / "a.csv").write_text(accounts)
            args += ["--accounts", str(d / "a.csv")]
        if out:
            args += ["--out", str(d / "o.csv")]
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = dm.main(args)
        return code, buf.getvalue(), list(csv.DictReader(open(d / "o.csv"))) if (d / "o.csv").exists() else None


def row(quote="the import is missing here", who="Acme", day="2026-03-01", kind="tried", idea="Import", blocks="use", f="m.txt"):
    return f'{idea},{who},{day},"{quote}",{f},{kind},{blocks},3,no\n'


def test_quote_over_a_line_break_with_reply_marks_and_curly_quotes():
    assert run(row('gave up, because the import is ""missing"" here'))[0] == 0
    assert run(row("I gave up ... missing"))[0] == 0


def test_an_invented_quote_is_named_and_not_counted():
    code, out, ideas = run(row() + row("we need roles right now", idea="Roles"), out=True)
    assert code == 1 and "QUOTE NOT IN m.txt" in out
    assert [i["asks"] for i in ideas if i["item"] == "Roles"] == ["0"]


def test_words_in_the_wrong_order_are_not_found():
    assert "QUOTE NOT IN" in run(row("missing here ... I gave up"))[1]


def test_accounts_not_messages():
    out = run(row(who=f"ann{AT}acme.com") + row(who=f"Bob <bob{AT}acme.com>") + row(who=f"x{AT}gmail.com") + row(who=f"y{AT}gmail.com"), out=True)
    assert out[2][0]["asks"] == "3"
    assert "ann" not in out[1] and "bob" not in out[1].casefold() and "x" + AT not in out[1]


def test_wish_needs_two_days_and_led_never_counts():
    assert run(row(kind="wish") + row(kind="wish"), out=True)[2][0]["asks"] == "0"
    assert run(row(kind="WISH") + row(kind="wish", day="2026-03-04"), out=True)[2][0]["asks"] == "1"
    assert run(row(kind="led") + row(kind="led", day="2026-03-04"), out=True)[2][0]["who"] == "nobody"


def test_money_with_thousands_and_a_plan_that_cannot_be_read():
    code, out, ideas = run(row(), accounts='account,plan,monthly\nACME,Paying,"$1,234.50"\nB,gold,3\n', out=True)
    assert "1,234.50 a month from those who pay" in out and ideas[0]["who"] == "paying" and code == 1 and 'plan "gold"' in out


def test_nothing_read_is_never_ok():
    assert run("")[0] == 2 and run(row(), mail=None)[0] == 2 and run(row("made up by me"))[0] == 2
    assert run("a,b\n", head="idea,account\n")[0] == 2 and run(b"")[0] == 2
    assert dm.main(["/no/file.csv", "--inbox", "/no/folder"]) == 2


def test_bad_date_unknown_kind_and_short_quote_are_reported():
    out = run(row() + row(day="1/3/26") + row(kind="maybe") + row("gave up"))[1]
    assert "Not counted: 3" in out and "is not like 2026-03-09" in out and 'kind is "maybe"' in out and "under three words" in out


def test_never_writes_over_a_file():
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t, "o.csv")
        p.write_text("mine")
        assert dm.main([str(ROOT / "scripts/sample/evidence.csv"), "--inbox", str(ROOT / "scripts/sample/inbox"), "--out", str(p)]) == 2
        assert p.read_text() == "mine"


def test_worked_example_shows_what_the_script_prints():
    buf = io.StringIO()
    s = ROOT / "scripts/sample"
    with contextlib.redirect_stdout(buf):
        assert dm.main([str(s / "evidence.csv"), "--inbox", str(s / "inbox"), "--accounts", str(s / "accounts.csv")]) == 1
    assert buf.getvalue().strip() in (ROOT / "references/worked-example.md").read_text()


def rank(ideas):
    """What next_build.py says to the file that --out wrote."""
    spec2 = importlib.util.spec_from_file_location("next_build", ROOT / "scripts/next_build.py")
    nb = importlib.util.module_from_spec(spec2)
    spec2.loader.exec_module(nb)
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t, "o.csv")
        with open(p, "w", newline="") as f:
            w = csv.DictWriter(f, ideas[0].keys())
            w.writeheader()
            w.writerows(ideas)
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            nb.main([str(p)])
        return buf.getvalue()


def test_a_misquoted_line_is_never_dropped():
    """A blind reader of 2026-12-31: a customer who cancelled over export time-outs ended as DROP because of one changed verb."""
    mail = MAIL + "We cancel today, the export ran into a time-out three times this week.\n"
    bad = row("We cancelled today, the export ran into a time-out three times", who="Lind", kind="left", idea="Export")
    code, out, ideas = run(row() + bad, mail=mail, out=True)
    assert code == 1 and 'Closest there: "We cancel today, the export ran into a time-out three times this week."' in out, out
    assert "LOOK AGAIN" in out and "NOBODY ASKED" not in out, out
    text = rank(ideas)
    assert " 1. CHECK QUOTE    Export (3 d)" in text and "quote not found, look again" in text and "DROP" not in text, text
    assert "0 of them for things nobody asked for" in text, text


def test_a_row_that_could_not_be_read_is_not_a_no():
    for bad in (row(day="1/3/26", idea="Export"), row(kind="maybe", idea="Export"), row(f="gone.txt", idea="Export")):
        assert "CHECK QUOTE    Export" in rank(run(row() + bad, out=True)[2]), bad
    # a yes to your own question never counts, found or not. A found quote of somebody else decides alone
    assert "DROP           Export" in rank(run(row() + row("never said this at all", kind="led", idea="Export"), out=True)[2])
    assert "CHECK QUOTE" not in rank(run(row() + row("never said this at all"), out=True)[2])
    assert "nothing like it there" in run(row() + row("purple bicycles fly north", idea="Export"))[1]


# From an independent review on 31 December 2026.
def test_money_that_can_mean_two_things_is_named_and_not_added():
    for bad in ("€1.200", "1200/year", "1200 p.a.", "100 per seat", "-50", "about 100", "1.200 EUR a month", "1200 a year"):
        assert dm.money(bad) is None, bad
    for text, want in (("$1,234.50", 1234.5), ("1200", 1200), ("€ 49", 49), ("49 EUR", 49), ("49.90 €/month", 49.9), ("49/mo", 49), ("USD 30 per month", 30),
                       ("Rs. 1,200", 1200), ("0", 0), ("12.5", 12.5), ("US$20 monthly", 20), ("1,200.500", 1200.5)):
        assert dm.money(text) == want, (text, dm.money(text))
    code, out, _ = run(row() + row(who="Beta"), accounts="account,plan,monthly\nAcme,paying,€1.200\nBeta,paying,1200/year\n")
    assert code == 1 and "a month from those who pay" not in out and "€1.200" in out and "1200/year" in out


def test_no_control_codes_on_the_screen():
    code, out, _ = run(row("I gave up \x1b[2Jbecause\n the import", idea="Im\x1b[31mport‮"), mail="I gave up \x1b[2Jbecause\n the import is bad")
    assert "\x1b" not in out and "‮" not in out and '"I gave up [2Jbecause the import"' in out, out
