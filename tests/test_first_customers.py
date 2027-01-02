import contextlib
import importlib.util
import io
import pathlib
import re
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/go-to-market-strategist-agent"
spec = importlib.util.spec_from_file_location("first_customers", SKILL / "scripts/first_customers.py")
fc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fc)
HEAD = (SKILL / "references/channels.csv").read_text().splitlines()[0] + "\n"
ROW = "{},any,1,10,message,messages,40,a reply,30,60,2,8,2,0,0,nobody has it\n"


def run(line, table=None):
    out = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        args = line.split("|")
        if table is not None:
            p = pathlib.Path(tmp, "c.csv")
            p.write_text(table, encoding="utf-8")
            args += ["--channels", str(p)]
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            try:
                rc = fc.main(args)
            except SystemExit as e:
                rc = e.code
    return rc, out.getvalue() + str(rc)


BASE = "--price|29|--per|month|--hours|5"


def test_sums_on_one_row():
    rc, said = run(BASE, HEAD + ROW.format("Known"))
    # 5 x 30 / 7 = 21.4 hours. 40 messages take 1 + 40 x 10 / 60 = 7.7 hours. 2 to 8 in 100 say yes. 29 x 6 x 80% = 139.
    assert rc == 0 and "40 messages in 8 hours. Customers: 0.8 to 3.2" in said and "about 139 in all" in said
    assert "Stop after 10 messages without a reply" in said and "4% to 45%" in said  # e^-3.2 and e^-0.8


def test_the_plan_never_spends_more_hours_than_there_are():
    for hours in ("1", "3", "5", "12", "40"):
        said = run(f"--price|49|--per|month|--hours|{hours}|--buyer|local|--cash|600")[1]
        used = [int(h) for h in re.findall(r", (\d+) hours\)", said)]
        assert used and sum(used) <= float(hours) * 30 / 7 + 1, (hours, said)


def test_price_time_and_cash_leave_channels_out():
    said = run("--price|9|--per|month|--hours|5|--buyer|business")[1]
    assert "Strangers who fit (email or message): a customer brings 108 a year" in said
    assert "search: the first sign comes after about 90 days" in said and "one placement costs about 250" in said
    assert "Your own articles in search: 8" in run(BASE + "|--days|180")[1]


def test_nothing_fits_is_not_a_pass():
    rc, said = run("--price|29|--per|month|--hours|0.1")
    assert rc == 1 and "No channel fits" in said


def test_numbers_as_people_write_them():
    assert "about 988 in all" in run("--price|$1,234.50|--per|once|--hours|5")[1]
    for bad, word in (("--price|abc|--per|month|--hours|5", "not a number"), ("--price|2026-11-09|--per|year|--hours|5", "not a number"),
                      ("--price|0|--per|month|--hours|5", "above 0"), ("--price|9|--hours|5", "required"), (BASE + "|--margin|120", "more than 100")):
        rc, said = run(bad)
        assert rc == 2 and word in said, (bad, said)


def test_bad_tables_are_named():
    assert "no channels in it" in run(BASE, "")[1] and "no channels in it" in run(BASE, HEAD)[1]
    assert "no column named" in run(BASE, "channel,buyer\na,any\n")[1]
    assert "row 2, column yes_low" in run(BASE, HEAD + ROW.format("A").replace(",2,8,", ",two,8,"))[1]
    assert "low rate is above" in run(BASE, HEAD + ROW.format("A").replace(",2,8,", ",9,8,"))[1]
    assert 'Friends, "old" ones: 40' in run(BASE, HEAD + ROW.format('"Friends, ""old"" ones"'))[1]


def test_a_bad_table_is_a_wrong_input_not_nothing_fits():
    # exit 1 means "no channel fits"; a broken table must say 2, as the usage line promises
    for table in ("", "channel,buyer\na,any\n", HEAD + ROW.format("A").replace(",2,8,", ",two,8,")):
        assert run(BASE, table)[0] == 2, table
    assert run(BASE + "|--channels|/no/such/file.csv")[0] == 2


def test_the_value_of_a_customer_says_when_it_is_a_guess():
    said = run(BASE)[1]
    assert "is a guess: 80 in 100 left after cost and a stay of 6 months" in said, said
    said = run(BASE + "|--stay|12|--margin|70")[1]
    assert "a guess" not in said and "about 244 in all." in said, said
    said = run("--price|500|--per|once|--hours|5")[1]
    assert "6 months" not in said and "is a guess: 80 in 100" in said, said


def test_the_readme_capture_matches_a_run_on_the_shipped_table():
    block = (ROOT / "README.md").read_text(encoding="utf-8").split("```text\n$ python3 first_customers.py --price 29 --per month --hours 5 --buyer business\n")[1].split("```")[0]
    said = run(BASE + "|--buyer|business")[1]
    for line in block.splitlines():
        if line.strip() and line.strip() != "...":
            assert line in said, line

