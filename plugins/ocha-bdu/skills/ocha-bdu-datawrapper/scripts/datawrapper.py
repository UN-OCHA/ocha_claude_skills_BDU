#!/usr/bin/env python3
"""Datawrapper through its API, for the OCHA BDU (shared account ochavisual@un.org, team "OCHA").

Each person makes THEIR OWN API token on the shared account and stores it on their computer only,
in ~/.claude/tokens.json, under "datawrapper_api_token" (set by `setup`, in a private pop-up).

Commands (Windows: `python` or `py` instead of `python3`):
  status                                   connected? as which account, which teams?
  open-settings                            opens the Datawrapper page where tokens are made
  setup                                    paste the token into a private pop-up; checked, then stored
  folders [--find TEXT]                    the OCHA team's folder tree, with folder ids and chart counts
  list FOLDER_ID                           the charts in one folder
  find TEXT                                charts whose title contains TEXT
  info CHART                               title, folder, published version, hand-edited cells, columns
  get-data CHART [--out FILE]              the chart's data as CSV (to the screen, or to FILE)
  put-data CHART FILE --backup FILE        replace the data; refuses if the column headers change
           [--allow-new-headers]
  publish CHART                            (re)publish: the web only changes after this
  export CHART --out FILE --width PX       PNG/SVG/PDF export, written over FILE in one step
         [--format svg|png|pdf] [--height auto|PX] [--full] [--transparent] [--zoom N]
  copy CHART --folder FOLDER_ID [--title TEXT]   copy a chart into a folder
  move CHART --folder FOLDER_ID            move a chart to another folder
  patch CHART JSON                         change title or metadata (JSON merge, e.g. show values)
  new-folder NAME --parent FOLDER_ID       make a folder inside another one

CHART is the 5-character chart id (e.g. NjTni) or any Datawrapper link that contains it.
Nothing secret is ever printed.
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import webbrowser

TOKENS = os.path.expanduser("~/.claude/tokens.json")
KEY = "datawrapper_api_token"
# Javier set his Mac up before this skill existed; his token lives under this older name.
LEGACY_KEYS = ["datawrapper_ochavisual_api_token"]
API = "https://api.datawrapper.de/v3"
SETTINGS_URL = "https://app.datawrapper.de/account/api-tokens"
TEAM = "ocha"

# Windows consoles default to a Western code page: chart titles with en dashes or accents crashed
# print(). Load-bearing: output is UTF-8 on every system, and files are written as bytes.
for _stream in (sys.stdout, sys.stderr):
    try:
        _stream.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


# --- tokens.json --------------------------------------------------------------------------------

def load():
    if not os.path.exists(TOKENS):
        return {}
    with open(TOKENS, encoding="utf-8") as f:
        return json.load(f)


def save(d):
    os.makedirs(os.path.dirname(TOKENS), exist_ok=True)
    tmp = TOKENS + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(d, f, indent=2)
    try:
        os.chmod(tmp, 0o600)
    except OSError:
        pass
    os.replace(tmp, TOKENS)


NOT_SET_UP = ("Datawrapper is not connected on this computer yet. "
              "Follow the one-time setup in the ocha-bdu-datawrapper skill (section 1).")


def token():
    d = load()
    for k in [KEY] + LEGACY_KEYS:
        if d.get(k):
            return d[k]
    sys.exit(NOT_SET_UP)


# --- private pop-up (same pattern as ocha-bdu-dropbox-links) ----------------------------------------

TITLE = "Datawrapper - stored on this computer only"


def ask_private(prompt):
    """A pop-up with hidden input, so the token never touches the chat or the terminal output.
    Mac: the system dialog. Windows (and others): a small Python window, or Windows PowerShell's
    own sign-in box when Python has no window kit."""
    value = None
    if sys.platform == "darwin":
        import subprocess
        safe = prompt.replace("\\", "\\\\").replace('"', '\\"')
        script = (f'display dialog "{safe}" default answer "" with hidden answer '
                  f'with title "{TITLE}" buttons {{"Cancel","Save"}} default button "Save"')
        r = subprocess.run(["osascript", "-e", script, "-e", "text returned of result"],
                           capture_output=True, text=True)
        value = r.stdout if r.returncode == 0 else None
    else:
        try:
            value = _ask_private_tk(prompt)
        except ImportError:
            if sys.platform != "win32":
                sys.exit("No private pop-up available on this computer (Python's tkinter is missing).")
            value = _ask_private_powershell(prompt)
    if not value or not value.strip():
        sys.exit("Setup cancelled - nothing saved.")
    return value.strip()


def _ask_private_tk(prompt):
    import tkinter as tk
    root = tk.Tk()
    root.title(TITLE)
    root.attributes("-topmost", True)        # must not open behind the Claude app
    root.resizable(False, False)
    result = {}
    tk.Label(root, text=prompt, padx=16, pady=12, justify="left").pack(anchor="w")
    entry = tk.Entry(root, show="*", width=56)
    entry.pack(padx=16, fill="x")

    def done(_=None):
        result["v"] = entry.get()
        root.destroy()
        return "break"

    row = tk.Frame(root, pady=12)
    row.pack()
    tk.Button(row, text="Cancel", width=10, command=root.destroy).pack(side="left", padx=4)
    tk.Button(row, text="Save", width=10, command=done, default="active").pack(side="left", padx=4)
    entry.bind("<Return>", done)
    root.bind("<Escape>", lambda _: root.destroy())
    root.after(200, entry.focus_force)
    root.mainloop()
    return result.get("v")


def _ask_private_powershell(prompt):
    import subprocess
    ps = ("$c = Get-Credential -UserName 'Datawrapper' -Message $env:DW_PROMPT; "
          "if ($c) { [Console]::Out.Write($c.GetNetworkCredential().Password) }")
    r = subprocess.run(["powershell.exe", "-NoProfile", "-Command", ps], capture_output=True, text=True,
                       env=dict(os.environ, DW_PROMPT=prompt + "  (paste it in the Password box)"))
    return r.stdout if r.returncode == 0 else None


# --- HTTP ---------------------------------------------------------------------------------------

def call(method, path, body=None, content_type=None, tok=None, raw=False):
    """Returns (status, parsed JSON or bytes). Exits with a plain message on auth failures:
    a failing token is a stop, never something to route around."""
    headers = {"Authorization": "Bearer " + (tok or token())}
    data = None
    if body is not None:
        if isinstance(body, (bytes, bytearray)):
            data = bytes(body)
        else:
            data = json.dumps(body).encode("utf-8")
            content_type = content_type or "application/json"
        headers["Content-Type"] = content_type
    req = urllib.request.Request(API + path, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            payload = r.read()
            status = r.status
    except urllib.error.HTTPError as e:
        payload, status = e.read(), e.code
    if status in (401, 403):
        msg = payload.decode("utf-8", "replace")[:300]
        sys.exit(f"Datawrapper refused the token ({status}): {msg}\n"
                 "If it says the token is invalid, make a new one (setup). If it says a scope is "
                 "missing, add it to the token on the API tokens page (Edit) - see the skill, section 1.")
    if raw:
        return status, payload
    text = payload.decode("utf-8", "replace")
    try:
        return status, (json.loads(text) if text.strip() else {})
    except ValueError:
        return status, text


def must(status, payload, what):
    if status >= 300:
        sys.exit(f"FAIL {what}: HTTP {status}: {str(payload)[:400]}")
    return payload


def chart_id(s):
    """A bare id (NjTni) or a link: datawrapper.dwcdn.net/NjTni/5/, app.datawrapper.de/chart/NjTni/...,
    www.datawrapper.de/_/NjTni/. The id is the first 5-character path segment."""
    s = s.strip()
    if re.fullmatch(r"[A-Za-z0-9]{5}", s):
        return s
    for seg in urllib.parse.urlparse(s if "//" in s else "//" + s).path.split("/"):
        # "chart" and friends are 5 letters too: app.datawrapper.de/chart/<id>/...
        if re.fullmatch(r"[A-Za-z0-9]{5}", seg) and seg not in ("chart", "embed", "table", "share"):
            return seg
    sys.exit(f"Not a chart id or Datawrapper link: {s}")


def get_chart(cid):
    return must(*call("GET", f"/charts/{cid}"), f"read chart {cid}")


def get_data(cid):
    status, b = call("GET", f"/charts/{cid}/data", raw=True)
    return must(status, b, f"read data of {cid}")


def norm(b):
    return b.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n").rstrip("\n")


def header(b):
    t = norm(b)
    return t.split("\n", 1)[0] if t else ""


def write_atomic(path, data):
    path = os.path.abspath(os.path.expanduser(path))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".part"
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, path)        # one step: a linked file is never half-written
    return path


# --- commands -----------------------------------------------------------------------------------

def cmd_status(_):
    d = load()
    if not any(d.get(k) for k in [KEY] + LEGACY_KEYS):
        print("NOT SET UP - " + NOT_SET_UP)
        return
    status, me = call("GET", "/me")
    if status != 200:
        sys.exit(f"FAIL: the token did not work (HTTP {status}). Run setup again.")
    teams = ", ".join(t.get("name", t.get("id")) for t in me.get("teams", [])) or "none"
    print(f"READY - connected to the Datawrapper account {me.get('email')} (teams: {teams})")
    if not any(t.get("id") == TEAM for t in me.get("teams", [])):
        print("WARNING: this account is not in the OCHA team, so BDU's charts are not visible. "
              "The token must be made while signed in as ochavisual@un.org.")


def cmd_open_settings(_):
    webbrowser.open(SETTINGS_URL)
    print("Opened " + SETTINGS_URL)


def cmd_setup(_):
    tok = ask_private("Paste the Datawrapper API token you just created "
                      "(it starts with letters and numbers, about 64 characters).")
    status, me = call("GET", "/me", tok=tok)
    if status != 200 or not isinstance(me, dict):
        sys.exit(f"That token was not accepted (HTTP {status}). Nothing saved. "
                 "Copy it again from the pop-up Datawrapper showed when you created it.")
    # Test the scopes the skill needs, with reads only: folders, then one chart's data.
    s_f, folders = call("GET", "/folders?compact=1", tok=tok)
    if s_f != 200:
        sys.exit("The token works but cannot read folders: tick folder:read (and the other scopes "
                 "in the skill, section 1) on the token, then run setup again. Nothing saved.")
    d = load()
    d[KEY] = tok
    save(d)
    print(f"Connected to the Datawrapper account {me.get('email')}. Token stored on this computer only.")
    if not any(t.get("id") == TEAM for t in me.get("teams", [])):
        print("WARNING: this account is not in the OCHA team. BDU's charts live in the OCHA team on "
              "ochavisual@un.org: make the token while signed in as that account.")


def _walk(nodes, depth, find, out):
    for f in nodes:
        name = f.get("name", "").replace("\n", " ").replace("\xa0", " ").strip()
        charts = f.get("charts")
        n = charts if isinstance(charts, int) else len(charts or [])
        line = f"{'   ' * depth}{name}  [folder {f.get('id')}, {n} charts]"
        hit = not find or find.lower() in name.lower()
        sub = []
        # Inside a matching folder, show everything below it.
        _walk(f.get("folders", []), depth + 1, None if hit else find, sub)
        if hit or sub:
            out.append(line)
            out.extend(sub)


def cmd_folders(a):
    data = must(*call("GET", "/folders?compact=1"), "list folders")
    out = []
    for top in data.get("list", []):
        label = "OCHA team" if top.get("type") == "team" else f"{top.get('type')} {top.get('id')}"
        sub = []
        _walk(top.get("folders", []), 1, a.find, sub)
        if sub or not a.find:
            out.append(f"{label}  [{top.get('charts')} charts at the top level]")
            out.extend(sub)
    print("\n".join(out) or "No folder matches.")


def cmd_list(a):
    f = must(*call("GET", f"/folders/{a.folder}"), f"read folder {a.folder}")
    print(f"Folder {f.get('id')} {f.get('name')!r} (parent {f.get('parentId')})")
    for sub in f.get("children", []) or []:
        print(f"   subfolder {sub.get('id')} {sub.get('name')!r}")
    for c in f.get("charts", []):
        ch = get_chart(c["id"])
        print(f"   {ch['id']}  v{ch.get('publicVersion') or '-'}  {ch.get('type'):<22} {ch.get('title')}")


def cmd_find(a):
    q = urllib.parse.quote(a.text)
    res = must(*call("GET", f"/charts?search={q}&limit=100"), "search charts")
    for c in res.get("list", []):
        print(f"{c['id']}  folder {c.get('folderId')}  v{c.get('publicVersion') or '-'}  {c.get('title')}")
    print(f"{len(res.get('list', []))} found (searches titles, newest first, at most 100)")


def cmd_info(a):
    cid = chart_id(a.chart)
    c = get_chart(cid)
    md = c.get("metadata", {})
    changes = md.get("data", {}).get("changes", []) or []
    vis = md.get("visualize", {})
    print(f"{cid}  {c.get('title')}")
    print(f"   type {c.get('type')}, theme {c.get('theme')}, team {c.get('organizationId')}, folder {c.get('folderId')}")
    print(f"   published version {c.get('publicVersion') or 'never published'}: {c.get('publicUrl') or '-'}")
    print(f"   last changed {c.get('lastModifiedAt')}, last published {c.get('publishedAt')}")
    print(f"   edit: https://app.datawrapper.de/chart/{cid}/visualize")
    print(f"   title hidden on the chart: {md.get('describe', {}).get('hide-title', False)}")
    vl = vis.get("valueLabels")
    if isinstance(vl, dict) and "show" in vl:
        print(f"   show values: {vl.get('show')}" + ("   <- set to 'always' before a print export"
                                                    if vl.get('show') != 'always' else ""))
    print(f"   hand-edited cells (override pasted data): {len(changes)}")
    for ch in changes[:8]:
        print(f"      row {ch.get('row')} col {ch.get('column')}: {ch.get('previous')!r} -> {ch.get('value')!r}")
    emb = md.get("publish", {})
    print(f"   embed size {emb.get('embed-width')} x {emb.get('embed-height')} px")
    print(f"   columns: {header(get_data(cid))}")


def cmd_get_data(a):
    cid = chart_id(a.chart)
    b = get_data(cid)
    if a.out:
        print("Saved " + write_atomic(a.out, b))
    else:
        sys.stdout.write(b.decode("utf-8-sig"))
        if not b.endswith(b"\n"):
            print()


def cmd_put_data(a):
    cid = chart_id(a.chart)
    with open(os.path.expanduser(a.file), "rb") as f:
        new = f.read()
    old = get_data(cid)
    if header(old) != header(new) and not a.allow_new_headers:
        sys.exit("REFUSED: the column headers differ, and colours and number formats are keyed to them.\n"
                 f"   now: {header(old)}\n   new: {header(new)}\n"
                 "Keep the headers exactly (spaces included), or rerun with --allow-new-headers and "
                 "set the colours and formats again afterwards.")
    print("Backup of the current data: " + write_atomic(a.backup, old))
    must(*call("PUT", f"/charts/{cid}/data", body=new, content_type="text/csv; charset=utf-8"),
         f"upload data to {cid}")
    back = get_data(cid)
    if norm(back) != norm(new):
        sys.exit("FAIL: the data read back differs from what was sent. Check the chart; the backup above "
                 "holds the previous data.")
    changes = get_chart(cid).get("metadata", {}).get("data", {}).get("changes", []) or []
    print(f"OK - data replaced and read back identical ({len(norm(new).splitlines())} lines). Not published yet.")
    if changes:
        print(f"NOTE: {len(changes)} hand-edited cell(s) still override the data (see `info`). "
              "If they are not wanted: Check & Describe > Revert changes, in the Datawrapper editor.")


def cmd_publish(a):
    cid = chart_id(a.chart)
    before = get_chart(cid).get("publicVersion")
    res = must(*call("POST", f"/charts/{cid}/publish"), f"publish {cid}")
    after = get_chart(cid)
    url = after.get("publicUrl") or (res.get("url") if isinstance(res, dict) else "")
    print(f"OK - {cid} published: version {before} -> {after.get('publicVersion')}  {url}")
    print("Older version links (/1/, /2/...) now redirect to this one, so embeds update by themselves.")


def cmd_export(a):
    cid = chart_id(a.chart)
    q = {"unit": "px", "mode": "rgb", "width": a.width, "height": a.height,
         "plain": "false" if a.full else "true", "transparent": "true" if a.transparent else "false"}
    if a.zoom and a.format == "png":
        q["zoom"] = a.zoom
    status, b = call("GET", f"/charts/{cid}/export/{a.format}?" + urllib.parse.urlencode(q), raw=True)
    must(status, b[:300], f"export {cid}")
    if a.format == "svg" and not b.lstrip().startswith(b"<svg"):
        sys.exit("FAIL: the export did not return an SVG; nothing written.")
    path = write_atomic(a.out, b)
    size = ""
    if a.format == "svg":
        m = re.search(rb'<svg[^>]*\swidth="([\d.]+)"[^>]*\sheight="([\d.]+)"', b[:600])
        if m:
            size = f" ({m.group(1).decode()} x {m.group(2).decode()} px)"
    print(f"OK - {a.format.upper()} of {cid}{size} written to {path}")
    if a.format == "svg":
        print("In InDesign, relink to this same path: updating the link alone can keep the old artwork.")


def cmd_copy(a):
    cid = chart_id(a.chart)
    res = must(*call("POST", f"/charts/{cid}/copy"), f"copy {cid}")
    new = res.get("id") if isinstance(res, dict) else None
    if not new:
        sys.exit(f"FAIL: no copy id came back: {str(res)[:300]}")
    title = a.title or re.sub(r"\s*\(Copy\)\s*$", "", res.get("title", ""))
    must(*call("PATCH", f"/charts/{new}", body={"folderId": int(a.folder), "title": title}), f"file {new}")
    c = get_chart(new)
    print(f"OK - copy {new} in folder {c.get('folderId')}: {c.get('title')} (not published)")


def cmd_move(a):
    cid = chart_id(a.chart)
    must(*call("PATCH", f"/charts/{cid}", body={"folderId": int(a.folder)}), f"move {cid}")
    print(f"OK - {cid} is now in folder {get_chart(cid).get('folderId')}")


def cmd_patch(a):
    cid = chart_id(a.chart)
    try:
        body = json.loads(a.json)
    except ValueError as e:
        sys.exit(f"Not valid JSON: {e}")
    must(*call("PATCH", f"/charts/{cid}", body=body), f"change {cid}")
    print(f"OK - {cid} changed (not published yet). Run `info` to check.")


def cmd_new_folder(a):
    parent = must(*call("GET", f"/folders/{a.parent}"), f"read folder {a.parent}")
    body = {"name": a.name, "parentId": int(a.parent)}
    if parent.get("teamId"):
        body["teamId"] = parent["teamId"]
    res = must(*call("POST", "/folders", body=body), "make folder")
    print(f"OK - folder {res.get('id')} {a.name!r} inside {parent.get('name')!r}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="cmd", required=True)
    s.add_parser("status").set_defaults(f=cmd_status)
    s.add_parser("open-settings").set_defaults(f=cmd_open_settings)
    s.add_parser("setup").set_defaults(f=cmd_setup)
    x = s.add_parser("folders"); x.add_argument("--find"); x.set_defaults(f=cmd_folders)
    x = s.add_parser("list"); x.add_argument("folder"); x.set_defaults(f=cmd_list)
    x = s.add_parser("find"); x.add_argument("text"); x.set_defaults(f=cmd_find)
    x = s.add_parser("info"); x.add_argument("chart"); x.set_defaults(f=cmd_info)
    x = s.add_parser("get-data"); x.add_argument("chart"); x.add_argument("--out"); x.set_defaults(f=cmd_get_data)
    x = s.add_parser("put-data"); x.add_argument("chart"); x.add_argument("file")
    x.add_argument("--backup", required=True, help="where to save the chart's current data first")
    x.add_argument("--allow-new-headers", action="store_true"); x.set_defaults(f=cmd_put_data)
    x = s.add_parser("publish"); x.add_argument("chart"); x.set_defaults(f=cmd_publish)
    x = s.add_parser("export"); x.add_argument("chart"); x.add_argument("--out", required=True)
    x.add_argument("--width", required=True, type=int); x.add_argument("--height", default="auto")
    x.add_argument("--format", default="svg", choices=["svg", "png", "pdf"])
    x.add_argument("--full", action="store_true", help="include title, notes and footer (default: just the chart)")
    x.add_argument("--transparent", action="store_true"); x.add_argument("--zoom", type=int)
    x.set_defaults(f=cmd_export)
    x = s.add_parser("copy"); x.add_argument("chart"); x.add_argument("--folder", required=True)
    x.add_argument("--title"); x.set_defaults(f=cmd_copy)
    x = s.add_parser("move"); x.add_argument("chart"); x.add_argument("--folder", required=True); x.set_defaults(f=cmd_move)
    x = s.add_parser("patch"); x.add_argument("chart"); x.add_argument("json"); x.set_defaults(f=cmd_patch)
    x = s.add_parser("new-folder"); x.add_argument("name"); x.add_argument("--parent", required=True)
    x.set_defaults(f=cmd_new_folder)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
