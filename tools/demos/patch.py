"""Small source changes that let each app run as a static demo. Fails if the upstream code changed."""
import pathlib, re, sys
app, fe, entry = sys.argv[1], pathlib.Path(sys.argv[2]), sys.argv[3]
def sub(rel, old, new):
    f = fe/rel; s = f.read_text(); assert old in s, f"{rel}: {old!r} not found"; f.write_text(s.replace(old, new))
for f in (fe/"src").rglob("*"):          # keep each demo's saved data separate
    if f.suffix in (".js", ".jsx") and not f.name.startswith("demo"):
        s = f.read_text(); t = re.sub(r"(?<![\w.])localStorage\b", "window.demoStore", s)
        if s != t: f.write_text(t)
e = fe/entry; e.write_text("import './demo.js'\n" + e.read_text())
sub("src/App.js" if app == "researchnest" else "src/App.jsx", "BrowserRouter", "HashRouter")
if app == "researchnest":
    sub("src/components/Auth/Login.js", 'href="/signup"', 'href="#/signup"')
    sub("src/components/Auth/SignUp.js", 'href="/login"', 'href="#/login"')
    sub("src/components/Auth/SignUp.js", 'navigate("/login")', 'navigate("/dashboard")')
    # upstream bug: updating one student replaced every other student's card
    sub("src/components/Dashboard/FacultyDashboard.js", "student.id === studentId ? student : transformed", "student.id === studentId ? { ...transformed, name: student.name, program: student.program, id: student.id } : student")
    # upstream header runs off the edge on phones
    sub("src/components/Navbar.js", 'justifyContent: "space-between",', 'justifyContent: "space-between", flexWrap: "wrap", gap: "8px",')
    sub("src/components/Navbar.js", 'gap: "12px",', 'gap: "12px", flexWrap: "wrap",')
else:
    # upstream has no phone layout, so phones get the desktop page zoomed out
    sub("index.html", "width=device-width, initial-scale=1.0", "width=1180")
    sub("src/pages/shared/Settings.jsx", "window.location.href = '/'", "window.location.hash = '#/'")
