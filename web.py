# ==========================================
# INTERNSHIP TRACKER - ADVANCED VERSION
# PART 1 OF 2
# ==========================================

from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs
from http.cookies import SimpleCookie
from datetime import date, datetime, timedelta
import sqlite3
import hashlib
import secrets
import html
import csv
import io


# ==========================================
# DATABASE SETTINGS
# ==========================================

DB = Path(__file__).with_name("applications.db")

STATUSES = [
    "Applied",
    "Interview",
    "Offer",
    "Rejected"
]

SESSIONS = {}


# ==========================================
# DATABASE CONNECTION
# ==========================================

def connect_db():

    connection = sqlite3.connect(DB)

    connection.row_factory = sqlite3.Row

    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            username TEXT UNIQUE NOT NULL,

            password_hash TEXT NOT NULL,

            salt TEXT NOT NULL

        )
    """)

    connection.execute("""
        CREATE TABLE IF NOT EXISTS applications (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            company TEXT NOT NULL,

            role TEXT NOT NULL,

            status TEXT DEFAULT 'Applied',

            applied_date TEXT,

            user_id INTEGER,

            location TEXT DEFAULT '',

            stipend TEXT DEFAULT '',

            duration TEXT DEFAULT '',

            deadline TEXT DEFAULT '',

            application_link TEXT DEFAULT '',

            notes TEXT DEFAULT ''

        )
    """)

    # Add missing columns to older databases.

    columns = [
        "applied_date",
        "user_id",
        "location",
        "stipend",
        "duration",
        "deadline",
        "application_link",
        "notes"
    ]

    existing_columns = [
        row["name"]
        for row in connection.execute(
            "PRAGMA table_info(applications)"
        ).fetchall()
    ]

    for column in columns:

        if column not in existing_columns:

            connection.execute(
                f"ALTER TABLE applications ADD COLUMN {column} TEXT"
            )

    # Fill missing application dates.

    connection.execute("""
        UPDATE applications
        SET applied_date = ?
        WHERE applied_date IS NULL
    """, (date.today().isoformat(),))

    connection.commit()

    return connection


# ==========================================
# SECURITY AND TEXT FUNCTIONS
# ==========================================

def safe(value):

    return html.escape(str(value or ""))


def hash_password(password, salt):

    return hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt.encode(),
        200000
    ).hex()


# ==========================================
# WEBSITE DESIGN
# ==========================================

def page_shell(title, content):

    return f"""

<!DOCTYPE html>

<html>

<head>

<meta charset="UTF-8">

<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>{safe(title)}</title>

<style>

* {{

    box-sizing: border-box;

    margin: 0;

    padding: 0;

}}

body {{

    font-family: Arial, sans-serif;

    background: #080d1b;

    color: #ffffff;

    min-height: 100vh;

    overflow-x: hidden;

}}

body::before {{

    content: "";

    position: fixed;

    width: 500px;

    height: 500px;

    background: #4834d4;

    filter: blur(150px);

    opacity: 0.18;

    top: -150px;

    left: -100px;

    z-index: -1;

}}

body::after {{

    content: "";

    position: fixed;

    width: 450px;

    height: 450px;

    background: #00cec9;

    filter: blur(160px);

    opacity: 0.12;

    bottom: -150px;

    right: -100px;

    z-index: -1;

}}


.navbar {{

    display: flex;

    justify-content: space-between;

    align-items: center;

    padding: 20px 6%;

    background: rgba(12, 18, 38, 0.9);

    border-bottom: 1px solid #252d45;

    position: sticky;

    top: 0;

    z-index: 100;

    backdrop-filter: blur(15px);

}}

.logo {{

    font-size: 22px;

    font-weight: bold;

    color: #ffffff;

}}

.logo span {{

    color: #7c6cff;

}}

.nav-links {{

    display: flex;

    gap: 22px;

}}

.nav-links a {{

    color: #c8d0e5;

    text-decoration: none;

    transition: 0.3s;

}}

.nav-links a:hover {{

    color: #8e82ff;

}}


.container {{

    width: 90%;

    max-width: 1200px;

    margin: 40px auto;

    animation: fadeIn 0.7s ease;

}}

.topbar {{

    display: flex;

    justify-content: space-between;

    align-items: center;

    gap: 20px;

    flex-wrap: wrap;

    margin-bottom: 30px;

}}

h1 {{

    font-size: 32px;

    margin-bottom: 10px;

}}

h2 {{

    margin-bottom: 20px;

}}

p {{

    color: #aeb8d0;

    line-height: 1.6;

}}

.eyebrow {{

    color: #9185ff;

    letter-spacing: 3px;

    font-size: 12px;

    font-weight: bold;

    margin-bottom: 12px;

}}


.grid {{

    display: grid;

    grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));

    gap: 20px;

    margin-bottom: 30px;

}}

.card {{

    background: rgba(20, 29, 54, 0.85);

    border: 1px solid #2a3554;

    border-radius: 18px;

    padding: 25px;

    margin-bottom: 22px;

    transition: 0.3s ease;

    backdrop-filter: blur(12px);

}}

.card:hover {{

    transform: translateY(-5px);

    border-color: #7568ff;

    box-shadow: 0 10px 30px rgba(80, 70, 200, 0.15);

}}

.card h1 {{

    color: #9287ff;

    font-size: 35px;

    margin-top: 10px;

}}

.section {{

    margin-top: 35px;

}}


input, select, textarea {{

    width: 100%;

    padding: 13px;

    margin: 9px 0 18px;

    border-radius: 9px;

    border: 1px solid #34415f;

    background: #0c1429;

    color: white;

    font-size: 14px;

    outline: none;

}}

input:focus, select:focus, textarea:focus {{

    border-color: #8175ff;

}}

textarea {{

    min-height: 100px;

    resize: vertical;

}}

label {{

    display: block;

    color: #d5dcf0;

    font-size: 14px;

    margin-top: 10px;

}}


.button {{

    display: inline-block;

    padding: 12px 18px;

    border: none;

    border-radius: 9px;

    background: #273450;

    color: white;

    text-decoration: none;

    cursor: pointer;

    font-size: 14px;

    transition: 0.3s;

    margin: 4px;

}}

.button:hover {{

    transform: translateY(-3px);

    background: #42547a;

}}

.primary {{

    background: #6958e8;

}}

.primary:hover {{

    background: #8273ff;

}}

.danger {{

    background: #b83250;

}}


table {{

    width: 100%;

    border-collapse: collapse;

    min-width: 750px;

}}

th, td {{

    padding: 15px;

    text-align: left;

    border-bottom: 1px solid #29334e;

}}

th {{

    color: #9388ff;

}}

td {{

    color: #d7def0;

}}

.badge {{

    display: inline-block;

    padding: 6px 10px;

    background: #3a315d;

    color: #c5baff;

    border-radius: 20px;

    font-size: 12px;

    margin-top: 5px;

}}

.error {{

    background: #512333;

    color: #ffb9c9;

    padding: 12px;

    border-radius: 8px;

    margin: 15px 0;

}}


.auth-wrap {{

    max-width: 450px;

    margin: 60px auto;

}}

.auth-wrap .card {{

    padding: 35px;

}}


@keyframes fadeIn {{

    from {{

        opacity: 0;

        transform: translateY(15px);

    }}

    to {{

        opacity: 1;

        transform: translateY(0);

    }}

}}


.bubble {{

    position: fixed;

    border-radius: 50%;

    background: rgba(133, 119, 255, 0.12);

    pointer-events: none;

    animation: floatBubble 12s infinite ease-in-out;

    z-index: -1;

}}

@keyframes floatBubble {{

    0% {{

        transform: translateY(100vh) scale(0.5);

        opacity: 0;

    }}

    50% {{

        opacity: 1;

    }}

    100% {{

        transform: translateY(-100px) scale(1.3);

        opacity: 0;

    }}

}}


.ripple {{

    position: fixed;

    border-radius: 50%;

    border: 2px solid rgba(150, 135, 255, 0.6);

    pointer-events: none;

    animation: rippleEffect 0.7s ease-out forwards;

    z-index: 9999;

}}

@keyframes rippleEffect {{

    from {{

        width: 0;

        height: 0;

        opacity: 1;

    }}

    to {{

        width: 130px;

        height: 130px;

        opacity: 0;

        margin-left: -65px;

        margin-top: -65px;

    }}

}}


@media(max-width: 650px) {{

    .navbar {{

        flex-direction: column;

        gap: 15px;

    }}

    .nav-links {{

        flex-wrap: wrap;

        justify-content: center;

    }}

    h1 {{

        font-size: 25px;

    }}

    .container {{

        width: 94%;

    }}

}}

</style>

</head>


<body>


<div class="navbar">

    <div class="logo">
        INTERNSHIP<span>TRACKER</span>
    </div>

    <div class="nav-links">

        <a href="/">Home</a>

        <a href="/applications">Applications</a>

        <a href="/export">Export CSV</a>

        <a href="/logout">Logout</a>

    </div>

</div>


<div class="container">

{content}

</div>


<script>

// Floating bubbles

for (let i = 0; i < 15; i++) {{

    let bubble = document.createElement("div");

    bubble.className = "bubble";

    let size = Math.random() * 50 + 15;

    bubble.style.width = size + "px";

    bubble.style.height = size + "px";

    bubble.style.left = Math.random() * 100 + "vw";

    bubble.style.animationDelay = Math.random() * 10 + "s";

    bubble.style.animationDuration = (Math.random() * 10 + 8) + "s";

    document.body.appendChild(bubble);

}}


// Click bubble transition

document.addEventListener("click", function(event) {{

    let ripple = document.createElement("div");

    ripple.className = "ripple";

    ripple.style.left = event.clientX + "px";

    ripple.style.top = event.clientY + "px";

    document.body.appendChild(ripple);

    setTimeout(() => {{

        ripple.remove();

    }}, 700);

}});

</script>


</body>

</html>

"""


# ==========================================
# LOGIN AND REGISTRATION PAGE
# ==========================================

def auth_page(title, message="", register=False):

    if register:

        heading = "Create Your Account"

        button = "Register"

        action = "/register"

        switch = 'Already registered? <a href="/login">Login here</a>'

    else:

        heading = "Welcome Back"

        button = "Login"

        action = "/login"

        switch = 'New user? <a href="/register">Create an account</a>'

    error = ""

    if message:

        error = f'<div class="error">{safe(message)}</div>'

    body = f"""

    <div class="auth-wrap">

        <div class="card">

            <div class="eyebrow">INTERNSHIP TRACKER</div>

            <h1 style="font-size:35px">{heading}</h1>

            <p>Manage your internship journey in one place.</p>

            {error}

            <form method="POST" action="{action}">

                <label>Username</label>

                <input
                    name="username"
                    required
                    minlength="3"
                    maxlength="30"
                    placeholder="Enter username"
                >

                <label>Password</label>

                <input
                    type="password"
                    name="password"
                    required
                    minlength="8"
                    placeholder="Minimum 8 characters"
                >

                <button
                    class="button primary"
                    style="width:100%"
                    type="submit"
                >
                    {button}
                </button>

            </form>

            <p>{switch}</p>

        </div>

    </div>

    """

    return page_shell(title, body)


# ==========================================
# PART 1 COMPLETE
# PART 2 WILL CONTAIN THE SERVER AND FEATURES
# ==========================================
# ==========================================
# PART 2 - DASHBOARD AND SERVER
# ==========================================


# ==========================================
# SESSION MANAGEMENT
# ==========================================

def get_session_user(handler):

    cookie = SimpleCookie()

    cookie.load(handler.headers.get("Cookie", ""))

    if "tracker_session" not in cookie:
        return None

    token = cookie["tracker_session"].value

    user_id = SESSIONS.get(token)

    if not user_id:
        return None

    connection = connect_db()

    user = connection.execute(
        "SELECT id, username FROM users WHERE id = ?",
        (user_id,)
    ).fetchone()

    connection.close()

    return user


def set_session_cookie(handler, token):

    handler.send_header(
        "Set-Cookie",
        f"tracker_session={token}; HttpOnly; SameSite=Lax; Path=/"
    )


def send_html(handler, content, status=200):

    handler.send_response(status)

    handler.send_header(
        "Content-Type",
        "text/html; charset=utf-8"
    )

    handler.end_headers()

    handler.wfile.write(content.encode("utf-8"))


def redirect(handler, location):

    handler.send_response(303)

    handler.send_header("Location", location)

    handler.end_headers()


def read_form(handler):

    length = int(handler.headers.get("Content-Length", 0))

    data = handler.rfile.read(length).decode("utf-8")

    return {
        key: values[0]
        for key, values in parse_qs(data).items()
    }


# ==========================================
# HOME DASHBOARD
# ==========================================

def home_page(user):

    connection = connect_db()

    user_id = user["id"]

    total = connection.execute(
        "SELECT COUNT(*) FROM applications WHERE user_id = ?",
        (user_id,)
    ).fetchone()[0]

    applied = connection.execute(
        "SELECT COUNT(*) FROM applications WHERE user_id = ? AND status = 'Applied'",
        (user_id,)
    ).fetchone()[0]

    interview = connection.execute(
        "SELECT COUNT(*) FROM applications WHERE user_id = ? AND status = 'Interview'",
        (user_id,)
    ).fetchone()[0]

    offers = connection.execute(
        "SELECT COUNT(*) FROM applications WHERE user_id = ? AND status = 'Offer'",
        (user_id,)
    ).fetchone()[0]

    rejected = connection.execute(
        "SELECT COUNT(*) FROM applications WHERE user_id = ? AND status = 'Rejected'",
        (user_id,)
    ).fetchone()[0]

    reminders = connection.execute(
        """
        SELECT company, role, applied_date
        FROM applications
        WHERE user_id = ?
        AND status = 'Applied'
        AND applied_date <= ?
        ORDER BY applied_date ASC
        """,
        (
            user_id,
            (date.today() - timedelta(days=7)).isoformat()
        )
    ).fetchall()

    connection.close()

    reminder_html = ""

    for item in reminders:

        reminder_html += f"""
        <div class="card">

            <h3>{safe(item["company"])}</h3>

            <p>{safe(item["role"])}</p>

            <p>Applied: {safe(item["applied_date"])}</p>

            <span class="badge">Follow-up reminder</span>

        </div>
        """

    if not reminders:

        reminder_html = """
        <div class="card">
            <p>No follow-up reminders right now.</p>
        </div>
        """

    body = f"""

    <div class="topbar">

        <div>

            <div class="eyebrow">YOUR WORKSPACE</div>

            <h1>Welcome, {safe(user["username"])}!</h1>

            <p>Manage your internship journey in one place.</p>

        </div>

        <a class="button danger" href="/logout">Logout</a>

    </div>


    <div class="grid">

        <div class="card">
            <p>Total Applications</p>
            <h1>{total}</h1>
        </div>

        <div class="card">
            <p>Applied</p>
            <h1>{applied}</h1>
        </div>

        <div class="card">
            <p>Interviews</p>
            <h1>{interview}</h1>
        </div>

        <div class="card">
            <p>Offers</p>
            <h1>{offers}</h1>
        </div>

        <div class="card">
            <p>Rejected</p>
            <h1>{rejected}</h1>
        </div>

    </div>


    <div class="section">

        <h2>Quick Actions</h2>

        <a class="button primary" href="/applications">
            Manage Applications
        </a>

        <a class="button" href="/export">
            Download CSV
        </a>

    </div>


    <div class="section">

        <h2>Follow-up Reminders</h2>

        {reminder_html}

    </div>

    """

    return page_shell("Home - Internship Tracker", body)


# ==========================================
# APPLICATIONS PAGE
# ==========================================

def applications_page(params, user):

    connection = connect_db()

    user_id = user["id"]

    search = params.get("search", [""])[0]

    selected_status = params.get("status", ["All"])[0]

    query = """
        SELECT *
        FROM applications
        WHERE user_id = ?
    """

    values = [user_id]

    if search:

        query += """
        AND (
            company LIKE ?
            OR role LIKE ?
        )
        """

        values.extend([
            "%" + search + "%",
            "%" + search + "%"
        ])

    if selected_status in STATUSES:

        query += " AND status = ?"

        values.append(selected_status)

    query += " ORDER BY id DESC"

    applications = connection.execute(
        query,
        values
    ).fetchall()

    connection.close()

    rows_html = ""

    for app in applications:

        applied_date = app["applied_date"] or ""

        try:

            applied = datetime.strptime(
                applied_date,
                "%Y-%m-%d"
            ).date()

            days = (date.today() - applied).days

        except ValueError:

            days = 0

        reminder = ""

        if days >= 7 and app["status"] == "Applied":

            reminder = '<span class="badge">Follow up</span>'

        status_options = ""

        for status in STATUSES:

            selected = ""

            if app["status"] == status:

                selected = "selected"

            status_options += f"""
            <option value="{status}" {selected}>
                {status}
            </option>
            """

        link_html = ""

        application_link = app["application_link"] or ""

        if application_link.startswith(("http://", "https://")):

            link_html = f"""
            <a
                href="{safe(application_link)}"
                target="_blank"
                rel="noopener noreferrer"
                class="button primary"
            >
                Open Application
            </a>
            """

        else:

            link_html = "<span>No link added</span>"

        rows_html += f"""

        <tr>

            <td>

                <strong>{safe(app["company"])}</strong>

            </td>

            <td>

                {safe(app["role"])}

            </td>

            <td>

                {safe(app["location"])}

            </td>

            <td>

                {safe(app["stipend"])}

            </td>

            <td>

                {safe(app["duration"])}

            </td>

            <td>

                {safe(app["deadline"])}

            </td>

            <td>

                {safe(app["status"])}

                {reminder}

                <form method="POST" action="/update">

                    <input
                        type="hidden"
                        name="id"
                        value="{app["id"]}"
                    >

                    <select name="status">

                        {status_options}

                    </select>

                    <button class="button" type="submit">
                        Update Status
                    </button>

                </form>

            </td>

            <td>

                {link_html}

            </td>

            <td>

                {safe(app["notes"])}

            </td>

            <td>

                <form
                    method="POST"
                    action="/delete"
                    onsubmit="return confirm('Delete this application?')"
                >

                    <input
                        type="hidden"
                        name="id"
                        value="{app["id"]}"
                    >

                    <button class="button danger" type="submit">
                        Delete
                    </button>

                </form>

            </td>

        </tr>

        """

    if not rows_html:

        rows_html = """
        <tr>
            <td colspan="10">
                No applications found. Add your first application above!
            </td>
        </tr>
        """

    body = f"""

    <div class="topbar">

        <div>

            <div class="eyebrow">APPLICATION MANAGER</div>

            <h1>My Applications</h1>

            <p>Store and manage all your internship opportunities.</p>

        </div>

        <a class="button" href="/">Home</a>

    </div>


    <div class="card">

        <h2>+ Add New Internship</h2>

        <form method="POST" action="/add">

            <label>Company Name *</label>

            <input
                type="text"
                name="company"
                placeholder="Example: Google"
                required
            >


            <label>Job Role *</label>

            <input
                type="text"
                name="role"
                placeholder="Example: AI Engineer Intern"
                required
            >


            <label>Location</label>

            <input
                type="text"
                name="location"
                placeholder="Example: Bangalore / Remote / Chennai"
            >


            <label>Stipend</label>

            <input
                type="text"
                name="stipend"
                placeholder="Example: ₹10,000 per month"
            >


            <label>Duration</label>

            <input
                type="text"
                name="duration"
                placeholder="Example: 3 Months"
            >


            <label>Application Deadline</label>

            <input
                type="date"
                name="deadline"
            >


            <label>Application Link</label>

            <input
                type="url"
                name="application_link"
                placeholder="https://company.com/careers"
            >


            <label>Personal Notes</label>

            <textarea
                name="notes"
                placeholder="Add interview details, requirements or reminders..."
            ></textarea>


            <button
                class="button primary"
                type="submit"
            >
                Save Internship
            </button>

        </form>

    </div>


    <div class="card">

        <h2>Search and Filter</h2>

        <form method="GET" action="/applications">

            <label>Search Company or Role</label>

            <input
                type="text"
                name="search"
                placeholder="Search..."
                value="{safe(search)}"
            >

            <label>Application Status</label>

            <select name="status">

                <option value="All">All Statuses</option>

                <option value="Applied">Applied</option>

                <option value="Interview">Interview</option>

                <option value="Offer">Offer</option>

                <option value="Rejected">Rejected</option>

            </select>

            <button class="button primary" type="submit">
                Search
            </button>

            <a class="button" href="/applications">
                Clear
            </a>

        </form>

    </div>


    <div class="card">

        <h2>My Internship Records</h2>

        <p>Scroll horizontally to see all application details.</p>

        <div style="overflow-x:auto; margin-top:20px">

            <table>

                <thead>

                    <tr>

                        <th>Company</th>

                        <th>Role</th>

                        <th>Location</th>

                        <th>Stipend</th>

                        <th>Duration</th>

                        <th>Deadline</th>

                        <th>Status</th>

                        <th>Application Link</th>

                        <th>Notes</th>

                        <th>Action</th>

                    </tr>

                </thead>

                <tbody>

                    {rows_html}

                </tbody>

            </table>

        </div>

    </div>

    """

    return page_shell("Applications - Internship Tracker", body)


# ==========================================
# CSV EXPORT
# ==========================================

def export_csv(user_id):

    connection = connect_db()

    applications = connection.execute(
        """
        SELECT
            company,
            role,
            location,
            stipend,
            duration,
            deadline,
            application_link,
            status,
            applied_date,
            notes

        FROM applications

        WHERE user_id = ?

        ORDER BY id DESC
        """,
        (user_id,)
    ).fetchall()

    connection.close()

    output = io.StringIO()

    writer = csv.writer(output)

    writer.writerow([
        "Company",
        "Role",
        "Location",
        "Stipend",
        "Duration",
        "Deadline",
        "Application Link",
        "Status",
        "Applied Date",
        "Notes"
    ])

    for app in applications:

        writer.writerow([
            app["company"],
            app["role"],
            app["location"],
            app["stipend"],
            app["duration"],
            app["deadline"],
            app["application_link"],
            app["status"],
            app["applied_date"],
            app["notes"]
        ])

    return output.getvalue()


# ==========================================
# MAIN SERVER
# ==========================================

class Tracker(BaseHTTPRequestHandler):


    # ======================================
    # GET REQUESTS
    # ======================================

    def do_GET(self):

        path = urlparse(self.path).path

        params = parse_qs(
            urlparse(self.path).query
        )

        user = get_session_user(self)


        # LOGIN PAGE

        if path == "/login":

            if user:

                redirect(self, "/")

                return

            send_html(
                self,
                auth_page("Login")
            )

            return


        # REGISTER PAGE

        if path == "/register":

            if user:

                redirect(self, "/")

                return

            send_html(
                self,
                auth_page(
                    "Register",
                    register=True
                )
            )

            return


        # LOGOUT

        if path == "/logout":

            cookie = SimpleCookie()

            cookie.load(
                self.headers.get("Cookie", "")
            )

            if "tracker_session" in cookie:

                token = cookie["tracker_session"].value

                SESSIONS.pop(token, None)

            self.send_response(303)

            self.send_header(
                "Location",
                "/login"
            )

            self.send_header(
                "Set-Cookie",
                "tracker_session=; Max-Age=0; Path=/"
            )

            self.end_headers()

            return


        # REQUIRE LOGIN

        if not user:

            redirect(self, "/login")

            return


        # CSV EXPORT

        if path == "/export":

            content = export_csv(user["id"])

            self.send_response(200)

            self.send_header(
                "Content-Type",
                "text/csv; charset=utf-8"
            )

            self.send_header(
                "Content-Disposition",
                'attachment; filename="internship_applications.csv"'
            )

            self.end_headers()

            self.wfile.write(
                content.encode("utf-8")
            )

            return


        # APPLICATIONS PAGE

        if path == "/applications":

            send_html(
                self,
                applications_page(params, user)
            )

            return


        # HOME PAGE

        send_html(
            self,
            home_page(user)
        )


    # ======================================
    # POST REQUESTS
    # ======================================

    def do_POST(self):

        path = urlparse(self.path).path

        data = read_form(self)


        # ==================================
        # REGISTER
        # ==================================

        if path == "/register":

            username = data.get(
                "username", ""
            ).strip()

            password = data.get(
                "password", ""
            )

            if (
                len(username) < 3
                or len(username) > 30
                or not username.replace(
                    "_", ""
                ).replace(
                    "-", ""
                ).isalnum()
            ):

                send_html(
                    self,
                    auth_page(
                        "Register",
                        "Username must be 3-30 characters and use only letters, numbers, _ or -.",
                        True
                    )
                )

                return


            if len(password) < 8:

                send_html(
                    self,
                    auth_page(
                        "Register",
                        "Password must contain at least 8 characters.",
                        True
                    )
                )

                return


            salt = secrets.token_hex(16)

            password_hash = hash_password(
                password,
                salt
            )

            connection = connect_db()

            try:

                cursor = connection.execute(
                    """
                    INSERT INTO users
                    (username, password_hash, salt)

                    VALUES (?, ?, ?)
                    """,
                    (
                        username,
                        password_hash,
                        salt
                    )
                )

                user_id = cursor.lastrowid

                connection.execute(
                    """
                    UPDATE applications

                    SET user_id = ?

                    WHERE user_id IS NULL
                    """,
                    (user_id,)
                )

                connection.commit()

            except sqlite3.IntegrityError:

                connection.close()

                send_html(
                    self,
                    auth_page(
                        "Register",
                        "Username already exists. Choose another username.",
                        True
                    )
                )

                return

            connection.close()

            token = secrets.token_hex(32)

            SESSIONS[token] = user_id

            self.send_response(303)

            self.send_header(
                "Location",
                "/"
            )

            set_session_cookie(
                self,
                token
            )

            self.end_headers()

            return


        # ==================================
        # LOGIN
        # ==================================

        if path == "/login":

            username = data.get(
                "username", ""
            ).strip()

            password = data.get(
                "password", ""
            )

            connection = connect_db()

            user = connection.execute(
                """
                SELECT *

                FROM users

                WHERE username = ?
                """,
                (username,)
            ).fetchone()

            connection.close()

            if not user:

                send_html(
                    self,
                    auth_page(
                        "Login",
                        "Invalid username or password."
                    )
                )

                return


            entered_hash = hash_password(
                password,
                user["salt"]
            )

            if not secrets.compare_digest(
                entered_hash,
                user["password_hash"]
            ):

                send_html(
                    self,
                    auth_page(
                        "Login",
                        "Invalid username or password."
                    )
                )

                return


            token = secrets.token_hex(32)

            SESSIONS[token] = user["id"]

            self.send_response(303)

            self.send_header(
                "Location",
                "/"
            )

            set_session_cookie(
                self,
                token
            )

            self.end_headers()

            return


        # ==================================
        # REQUIRE LOGIN
        # ==================================

        user = get_session_user(self)

        if not user:

            redirect(self, "/login")

            return


        user_id = user["id"]

        connection = connect_db()


        # ==================================
        # ADD INTERNSHIP
        # ==================================

        if path == "/add":

            company = data.get(
                "company", ""
            ).strip()

            role = data.get(
                "role", ""
            ).strip()

            location = data.get(
                "location", ""
            ).strip()

            stipend = data.get(
                "stipend", ""
            ).strip()

            duration = data.get(
                "duration", ""
            ).strip()

            deadline = data.get(
                "deadline", ""
            ).strip()

            application_link = data.get(
                "application_link", ""
            ).strip()

            notes = data.get(
                "notes", ""
            ).strip()


            if company and role:

                connection.execute(
                    """
                    INSERT INTO applications

                    (
                        company,
                        role,
                        status,
                        applied_date,
                        user_id,
                        location,
                        stipend,
                        duration,
                        deadline,
                        application_link,
                        notes
                    )

                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        company,
                        role,
                        "Applied",
                        date.today().isoformat(),
                        user_id,
                        location,
                        stipend,
                        duration,
                        deadline,
                        application_link,
                        notes
                    )
                )

                connection.commit()


        # ==================================
        # UPDATE STATUS
        # ==================================

        elif path == "/update":

            application_id = data.get("id")

            status = data.get("status")

            if (
                application_id
                and status in STATUSES
            ):

                connection.execute(
                    """
                    UPDATE applications

                    SET status = ?

                    WHERE id = ?

                    AND user_id = ?
                    """,
                    (
                        status,
                        application_id,
                        user_id
                    )
                )

                connection.commit()


        # ==================================
        # DELETE APPLICATION
        # ==================================

        elif path == "/delete":

            application_id = data.get("id")

            if application_id:

                connection.execute(
                    """
                    DELETE FROM applications

                    WHERE id = ?

                    AND user_id = ?
                    """,
                    (
                        application_id,
                        user_id
                    )
                )

                connection.commit()


        connection.close()

        redirect(
            self,
            "/applications"
        )


# ==========================================
# START WEBSITE
# ==========================================

if __name__ == "__main__":

    connect_db().close()

    print("------------------------------------")

    print("INTERNSHIP TRACKER STARTED")

    print("------------------------------------")

    print("Open: http://127.0.0.1:8000")

    print("Press Ctrl+C to stop.")

    server = HTTPServer(
        ("127.0.0.1", 8000),
        Tracker
    )

    server.serve_forever()
