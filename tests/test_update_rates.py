"""Tests for update_rates.py: the pull of the counts, the step that loses people and the hard inputs."""
import contextlib
import importlib.util
import io
import pathlib
import tempfile

S = pathlib.Path(__file__).resolve().parents[1] / "skills/go-to-market-strategist-agent/scripts"
spec = importlib.util.spec_from_file_location("update_rates", S / "update_rates.py")
u = importlib.util.module_from_spec(spec)
spec.loader.exec_module(u)
HEAD = "channel,tried,answered,talked,bought\n"


def run(text, *more, out=None):
    said = io.StringIO()
    with tempfile.TemporaryDirectory() as tmp:
        p = pathlib.Path(tmp, "c.csv")
        p.write_text(text, encoding="utf-8")
        args = [str(p), "--price", "29", "--per", "month", "--hours", "5", "--buyer", "business", *more]
        if out:
            args += ["--out", str(pathlib.Path(tmp, out))]
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
            try:
                rc = u.main(args)
            except SystemExit as e:
                rc = e.code
        made = pathlib.Path(tmp, out).read_text(encoding="utf-8") if out and out != "c.csv" and pathlib.Path(tmp, out).exists() else None
    return rc, said.getvalue(), made


def test_few_counts_move_a_little_and_many_move_nearly_all_the_way():
    assert u.blend(2, 8, 0, 0) == (2, 8)
    few, many = u.blend(2, 8, 10, 0), u.blend(2, 8, 1000, 10)
    assert 1.5 < few[0] < 2.2 and 6 < few[1] < 8
    assert 0.7 < many[0] < 1.2 and 1.3 < many[1] < 2, many
    assert u.blend(20, 300, 1, 5)[1] > 100  # sign-ups on one launch day are more than one for a try


def test_the_sample():
    rc, out, made = run((S / "counts.csv").read_text(encoding="utf-8"), out="mine.csv")
    assert rc == 0 and "30 to 60 was the guess, 31.1 to 50.5" in out and "TOO EARLY for a no. 0 bought from 24" in out
    assert made.splitlines()[0].startswith("channel,buyer,") and len(made.splitlines()) == 11 and "31.1,50.47" in made


def test_which_step_loses_people():
    assert "THE MESSAGE" in run(HEAD + "People you know,24,2,1,0\n")[1]
    assert "THE STEP TO A TALK" in run(HEAD + "People you know,24,12,2,0\n")[1]
    assert "THE PRICE OR THE PRODUCT" in run(HEAD + "People you know,24,14,11,0\n")[1]
    assert "no step stands out" in run(HEAD + "People you know,24,12,8,1\n")[1]
    assert "THE CHANNEL" in run(HEAD + '"Strangers who fit (email or message)","1,200",100,40,1\n')[1]


def test_hard_inputs():
    assert run("")[0] == 2 and run(HEAD)[0] == 2
    rc, out, _ = run("channel,tried\nPeople you know,3\n")
    assert rc == 2 and "answered, talked, bought" in out
    assert 'not in the channel list' in run(HEAD + "Radio,3,1,1,0\n")[1]
    for bad in ("2026-12-31", "-3", "1.5", ""):
        assert run(HEAD + f"People you know,{bad},1,1,0\n")[0] == 2, bad
    assert run(HEAD + "People you know,3,1,2,0\n")[0] == 2  # more talks than answers
    assert run(HEAD + "People you know,24,9,4,0\n", out="c.csv")[0] == 2  # never over a file


def test_two_rows_of_one_channel_are_added():
    assert "24 tried, 9 answered" in run(HEAD + "People you know,14,5,2,0\npeople you know,10,4,2,0\n")[1]


def test_the_counts_of_a_real_mailing():
    rc, said, _ = run(HEAD + "People you know,5000,200,20,1\n")
    assert rc == 0 and "5000 tried" in said and "loses most at:" in said, said


def test_luck_is_the_exact_sum():
    import math
    for tried in (1, 7, 60, 400):
        for hits in (0, 1, tried // 3, tried):
            for rate in (0, 0.5, 12, 50, 99, 100, 300):
                p = min(rate / 100, 0.999999)
                exact = sum(math.comb(tried, k) * p ** k * (1 - p) ** (tried - k) for k in range(hits + 1))
                assert abs(u.luck(tried, hits, rate) - exact) < 1e-9, (tried, hits, rate)


def test_one_talk_and_several_read_right():
    for counts, words in (("8,3,1,0", "1 talk is under"), ("24,9,4,0", "4 talks are under")):
        rc, said, _ = run(HEAD + f"People you know,{counts}\n")
        assert rc == 0 and words in said, said


def test_every_script_reads_on_python_3_9():
    """Before Python 3.12 a quote inside the braces of an f-string must differ from the quote around it."""
    import io as _io
    import tokenize
    start, end = getattr(tokenize, "FSTRING_START", None), getattr(tokenize, "FSTRING_END", None)
    for path in sorted(S.glob("*.py")):
        text = path.read_text(encoding="utf-8")
        compile(text, str(path), "exec")
        if start is None:
            continue  # this Python is older than 3.12: compile() has already said no
        around = []
        for tok in tokenize.generate_tokens(_io.StringIO(text).readline):
            if tok.type == end:
                around.pop()
            elif tok.type in (start, tokenize.STRING):
                quote = tok.string.lstrip("rRbBfFuU")
                quote = quote[:3] if quote[:3] in ('"""', "\'\'\'") else quote[:1]
                assert quote not in around, f"{path.name}:{tok.start[0]} needs Python 3.12"
                if tok.type == start:
                    around.append(quote)


def test_more_answers_than_tries_is_stopped():
    # one message gets at most one reply; it used to slip into the launch-day branch
    assert run(HEAD + "People you know,3,5,1,0\n")[0] == 2
    assert run(HEAD + "Launch day on one site,1,80,12,0\n")[0] == 0  # sign-ups on one launch can be many
    assert run(HEAD + "Answers in communities,10,30,2,0\n")[0] == 0  # one good answer brings many visits
