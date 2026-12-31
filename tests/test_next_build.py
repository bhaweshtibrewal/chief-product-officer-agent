import contextlib
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills/chief-product-officer-agent"
spec = importlib.util.spec_from_file_location("next_build", ROOT / "scripts/next_build.py")
nb = importlib.util.module_from_spec(spec)
spec.loader.exec_module(nb)
HEAD = "item,who,asks,blocks,days,by_hand,lost\n"


def run(text, *more):
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t, "i.csv")
        p.write_bytes(text if isinstance(text, bytes) else text.encode())
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = nb.main([str(p), *more])
        return code, buf.getvalue()


def test_each_rule():
    for row, want in (("a,paying,1,payment,9,yes,no", "BUILD"), ("a,nobody,,nothing,1,no,yes", "BUILD"), ("a,nobody,,nothing,1,yes,no", "DROP"),
                      ("a,trial,4,use,6,yes,no", "BY HAND FIRST"), ("a,trial,1,sale,12,no,no", "ASK FIRST"), ("a,trial,1,sale,2,no,no", "BUILD"),
                      ("a,nobody,,use,2,no,no", "ASK FIRST"), ("a,free,3,nothing,1,yes,no", "BUILD"),
                      ("a,paying,1,nothing,1,no,no", "ASK FIRST"), ("a,cancelled,1,use,2,no,no", "BUILD")):
        assert f" {want} " in run(HEAD + row + "\n")[1], (row, want)


def test_words_in_any_case_and_an_unknown_word_is_reported():
    code, out = run(HEAD + "a,PAYING,2,Payment,1,No,\nb,maybe,1,nothing,1,no,no\n")
    assert code == 1 and "BUILD" in out and 'line 3, b: who is "maybe"' in out


def test_numbers():
    assert nb.number("1,234.50") == 1234.5 and nb.number("3 days") == 3 and nb.number("~2d") == 2
    assert nb.number("a week") is None and nb.number("") is None and nb.number("1,5") is None


def test_missing_days_is_not_ranked_as_free_work():
    code, out = run(HEAD + "a,paying,1,sale,,no,no\nb,paying,1,sale,1,no,no\n")
    assert code == 1 and "ranked 1" in out and "days" in out


def test_nothing_read_is_never_ok():
    for t in ("", HEAD, "item,who\na,paying\n", HEAD + "a,x,1,sale,1,no,no\n"):
        code, out = run(t)
        assert code == 2 and "NOTHING RANKED" in out, out
    assert nb.main(["/no/such/file.csv"]) == 2


def test_comma_quote_semicolon_and_utf16():
    assert 'Import, "fast"' in run(HEAD + '"Import, ""fast""",paying,1,sale,1,no,no\n')[1]
    assert run((HEAD + "a,paying,1,sale,1,no,no\n").replace(",", ";").encode("utf-16"))[0] == 0


def test_the_week_is_not_overfilled():
    out = run(HEAD + "a,paying,3,payment,4,no,no\nb,paying,2,payment,4,no,no\nc,trial,2,sale,1,no,no\n")[1]
    assert out.count("[this week]") == 2 and "5 of 5 days" in out


def test_worked_example_and_reference_show_what_the_script_prints():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        assert nb.main([str(ROOT / "scripts/sample/ideas.csv")]) == 0
    assert buf.getvalue().strip() in (ROOT / "references/worked-example.md").read_text()
