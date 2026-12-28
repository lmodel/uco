"""Checks the upstream watch's decisions against stubbed GitHub API answers.

scripts/check_upstream_release.py asks the GitHub API about ucoProject/UCO.
These tests replace its one network call, `_get`, with a table of answers,
so they run offline. They show what the report says when a release or a
tag is newer, a release drops or changes a file, or the licence changes.
They also show it when the network fails or cuts an answer off, the UCO
Community adds a file, or the pinned tag moves.
"""

import http.client
import importlib.util
import json
import urllib.error
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
SCRIPT = ROOT / "scripts" / "check_upstream_release.py"
NEWER = "9.0.0"


@pytest.fixture
def watch():
    """A fresh copy of the script, so no test sees another's cached answers."""
    spec = importlib.util.spec_from_file_location("watch_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _tree(watch, extra=()):
    """A tree listing that holds the pinned files, files left out on purpose
    and any `extra` (path, sha) pairs."""
    entries = [
        {"path": path, "type": "blob", "sha": sha}
        for path, sha in watch.PINNED_BLOBS.items()
    ]
    for left_out in ("ontology/owl/owl.ttl", "tests/examples/hash_PASS_validation.ttl"):
        entries.append({"path": left_out, "type": "blob", "sha": "0" * 40})
    entries.append({"path": "ontology/uco", "type": "tree", "sha": "5" * 40})
    entries += [{"path": p, "type": "blob", "sha": s} for p, s in extra]
    return {"tree": entries, "truncated": False}


def _answers(watch, latest, tags=()):
    """What the API answers when nothing has changed since the pin, with
    `latest` as the latest release and `tags` as further tags, keyed by the
    address the script asks."""
    api = watch.API
    names = [latest, watch.PINNED_TAG, "1.4.0", "v0.3.0", *tags]
    answers = {
        f"{api}/releases/latest": {"tag_name": latest},
        f"{api}/tags?per_page=100": [{"name": n} for n in names],
        f"{api}/license": {"license": {"spdx_id": "Apache-2.0"}},
        f"{api}/git/ref/tags/{watch.PINNED_TAG}": {
            "object": {"type": "tag", "sha": "1" * 40}
        },
        f"{api}/git/tags/{'1' * 40}": {
            "object": {"type": "commit", "sha": watch.PINNED_COMMIT}
        },
    }
    for ref in {watch.PINNED_COMMIT, latest, *tags}:
        answers[f"{api}/git/trees/{ref}?recursive=1"] = _tree(watch)
    return answers


def _stub(watch, answers):
    """Make `_get` answer from the table: an exception is raised, a missing
    address is a 404, and anything else is returned as JSON."""

    def get(url):
        if url not in answers:
            raise urllib.error.HTTPError(url, 404, "Not Found", None, None)
        answer = answers[url]
        if isinstance(answer, Exception):
            raise answer
        return json.dumps(answer).encode()

    watch._get = get


def _run(watch, tmp_path):
    report = tmp_path / "report.md"
    code = watch.main(["--report", str(report)])
    return code, report.read_text(encoding="utf-8")


def test_nothing_changed(watch, tmp_path):
    """With the pinned release the latest and every blob as pinned, the watch
    reports the copy current and exits 0."""
    _stub(watch, _answers(watch, watch.PINNED_TAG))
    code, text = _run(watch, tmp_path)
    assert code == 0, text
    assert f"Latest release: UCO `{watch.PINNED_TAG}`, the pinned one." in text
    assert "Licence: Apache-2.0, as pinned." in text
    count = len(watch.PINNED_BLOBS)
    assert f"{count} of {count} copied files match" in text
    assert "For information" not in text


def test_a_newer_release_is_reported(watch, tmp_path):
    """A newer release sets attention even when it holds the pinned files
    unchanged, since UCO may change its shapes in files the copy reads."""
    _stub(watch, _answers(watch, NEWER))
    code, text = _run(watch, tmp_path)
    assert code == 1
    assert f"**UCO `{NEWER}` is out; the schema renders" in text
    assert (
        f"Latest release: UCO `{NEWER}`, which holds the pinned files unchanged."
        in text
    )


def test_a_newer_tag_without_a_release_is_reported(watch, tmp_path):
    """A tag newer than the pin counts before its GitHub release exists."""
    _stub(watch, _answers(watch, watch.PINNED_TAG, tags=("1.6.0",)))
    code, text = _run(watch, tmp_path)
    assert code == 1
    assert "**UCO `1.6.0` is out; the schema renders" in text


def test_a_release_that_drops_and_changes_files(watch, tmp_path):
    """A newer release without a pinned file, or with a changed one, is
    reported as such, not as a crash."""
    answers = _answers(watch, NEWER)
    tree = answers[f"{watch.API}/git/trees/{NEWER}?recursive=1"]
    tree["tree"] = [
        {**e, "sha": "2" * 40} if e["path"] == "LICENSE" else e
        for e in tree["tree"]
        if e["path"] != "ontology/uco/victim/victim.ttl"
    ]
    _stub(watch, answers)
    code, text = _run(watch, tmp_path)
    assert code == 1
    assert (
        f"**UCO `{NEWER}` no longer holds `ontology/uco/victim/victim.ttl`.**" in text
    )
    assert f"**UCO `{NEWER}` changes `LICENSE`.**" in text


def test_a_changed_licence_is_reported(watch, tmp_path):
    """A licence GitHub no longer reads as Apache-2.0 sets attention."""
    answers = _answers(watch, watch.PINNED_TAG)
    answers[f"{watch.API}/license"] = {"license": {"spdx_id": "NOASSERTION"}}
    _stub(watch, answers)
    code, text = _run(watch, tmp_path)
    assert code == 1
    assert (
        "**ucoProject/UCO's licence now reads as `NOASSERTION`, not Apache-2.0.**"
        in text
    )


def test_no_licence_is_reported(watch, tmp_path):
    """GitHub's 404, or a null licence, when it detects none is a finding,
    not a check that could not finish."""
    for answer in (None, {"license": None}):
        fresh = _answers(watch, watch.PINNED_TAG)
        if answer is None:
            del fresh[f"{watch.API}/license"]
        else:
            fresh[f"{watch.API}/license"] = answer
        _stub(watch, fresh)
        code, text = _run(watch, tmp_path)
        assert code == 1
        assert "licence now reads as no licence GitHub detects" in text
        assert "licence check could not finish" not in text


def test_a_network_failure_still_writes_a_report(watch, tmp_path):
    """A check that cannot reach the API is reported as unfinished, exits
    2, and leaves the other checks to run."""
    answers = _answers(watch, watch.PINNED_TAG)
    answers[f"{watch.API}/git/trees/{watch.PINNED_COMMIT}?recursive=1"] = (
        urllib.error.URLError(OSError("Connection refused"))
    )
    _stub(watch, answers)
    code, text = _run(watch, tmp_path)
    assert code == 2
    assert (
        "**The copy check could not finish: `<urlopen error Connection refused>`.**"
        in text
    )
    assert f"Latest release: UCO `{watch.PINNED_TAG}`, the pinned one." in text
    assert "Licence: Apache-2.0, as pinned." in text


def test_a_truncated_tree_is_reported_as_unfinished(watch, tmp_path):
    """A listing GitHub cut short cannot prove a file is gone, so the check
    stops instead of reporting it dropped."""
    answers = _answers(watch, watch.PINNED_TAG)
    answers[f"{watch.API}/git/trees/{watch.PINNED_COMMIT}?recursive=1"]["truncated"] = (
        True
    )
    _stub(watch, answers)
    code, text = _run(watch, tmp_path)
    assert code == 1
    assert "**The copy check could not finish: `the tree at" in text


def test_a_cut_off_or_odd_answer_could_not_finish(watch, tmp_path):
    """An answer cut off mid-read, or JSON of another shape, is a check that
    could not finish, and each check that reads it reports so."""
    answers = _answers(watch, watch.PINNED_TAG)
    answers[f"{watch.API}/license"] = http.client.IncompleteRead(b"{")
    answers[f"{watch.API}/releases/latest"] = ["not", "a", "release"]
    _stub(watch, answers)
    code, text = _run(watch, tmp_path)
    assert code == 1
    assert "**The licence check could not finish: `IncompleteRead" in text
    assert "**The release check could not finish: `" in text
    assert "**The copy check could not finish: `" in text


def test_the_apis_text_is_quoted(watch, tmp_path):
    """A tag name the API gives is quoted as code, so it cannot mention a
    person in the issue, and a backtick in it cannot end the quotation."""
    tag = "9.0.0 @someone`x"
    _stub(watch, _answers(watch, tag))
    text = _run(watch, tmp_path)[1]
    assert "**UCO `9.0.0 @someone'x` is out;" in text
    assert "@someone`" not in text


def test_an_answer_over_the_cap_is_refused(watch, monkeypatch):
    """The script reads at most MAX_BYTES of an answer, and one larger
    stops the check."""

    class Answer:
        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

        def read(self, size):
            return b"x" * size

    monkeypatch.setattr(watch.urllib.request, "urlopen", lambda req, timeout: Answer())
    with pytest.raises(ValueError, match="larger than"):
        watch._get(f"{watch.API}/releases/latest")


def test_a_file_the_community_adds_is_information_only(watch, tmp_path):
    """A file in a watched folder that the copy neither holds nor leaves out
    on purpose is reported, and is not a reason to fail."""
    answers = _answers(watch, watch.PINNED_TAG)
    answers[f"{watch.API}/git/trees/{watch.PINNED_COMMIT}?recursive=1"] = _tree(
        watch, [("ontology/uco/analysis/analysis-extra.ttl", "3" * 40)]
    )
    _stub(watch, answers)
    code, text = _run(watch, tmp_path)
    assert code == 0, text
    assert (
        "For information" in text
        and "`ontology/uco/analysis/analysis-extra.ttl`" in text
    )


def test_a_moved_tag(watch, tmp_path):
    """A pinned tag that names another commit sets attention."""
    answers = _answers(watch, watch.PINNED_TAG)
    answers[f"{watch.API}/git/tags/{'1' * 40}"] = {
        "object": {"type": "commit", "sha": "4" * 40}
    }
    _stub(watch, answers)
    code, text = _run(watch, tmp_path)
    assert code == 1
    assert f"**The tag {watch.PINNED_TAG} now names commit `444444444444`" in text


def test_the_token_never_follows_a_redirect(watch, monkeypatch):
    """The token goes in an unredirected header, and only to the API."""
    seen = []

    class Answer:
        def __enter__(self):
            return self

        def __exit__(self, *exc):
            return False

        def read(self, size=-1):
            return b"{}"

    def urlopen(req, timeout):
        seen.append(req)
        return Answer()

    monkeypatch.setenv("GITHUB_TOKEN", "secret")
    monkeypatch.setattr(watch.urllib.request, "urlopen", urlopen)
    watch._get(f"{watch.API}/releases/latest")
    watch._get("https://example.org/elsewhere")
    assert seen[0].unredirected_hdrs == {"Authorization": "Bearer secret"}
    assert "Authorization" not in seen[0].headers
    assert seen[1].unredirected_hdrs == {}


@pytest.mark.parametrize(
    ("err", "unanswered"),
    [
        (urllib.error.HTTPError("https://x.example", 403, "no", None, None), True),
        (urllib.error.HTTPError("https://x.example", 429, "wait", None, None), True),
        (urllib.error.HTTPError("https://x.example", 503, "busy", None, None), True),
        (urllib.error.URLError(ConnectionRefusedError()), True),
        (TimeoutError(), True),
        (http.client.IncompleteRead(b""), True),
        (urllib.error.HTTPError("https://x.example", 404, "gone", None, None), False),
        (urllib.error.HTTPError("https://x.example", 302, "moved", None, None), False),
        (urllib.error.URLError("refused a redirect"), False),
        (ValueError("another shape"), False),
        (FileNotFoundError("a pinned copy"), False),
    ],
)
def test_which_failures_mean_no_answer(watch, err, unanswered):
    """Only a source that refuses, is busy or breaks off did not answer."""
    assert watch._unanswered(err) is unanswered
