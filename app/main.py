from fastapi import FastAPI, Request, Form, Query
from fastapi.responses import HTMLResponse, JSONResponse, Response, RedirectResponse
from fastapi.staticfiles import StaticFiles
from typing import Optional
from pathlib import Path
from jinja2 import Template

app = FastAPI()

# Path ke folder 'site'
BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "site"
HTML_DIR = STATIC_DIR

# Mount folder /static ke direktori site
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")

# Untuk menyimpan semua pesan
pesan_list = []

# Fungsi untuk baca file HTML dari folder 'site'
def load_html(file_name: str):
    file_path = HTML_DIR / file_name
    return file_path.read_text(encoding="utf-8")

# ✅ Halaman HTML (GET)
@app.get("/", response_class=HTMLResponse)
async def index():
    return load_html("index.html")

@app.get("/portofolio", response_class=HTMLResponse)
async def portofolio():
    return load_html("portofolio.html")

@app.get("/kontak", response_class=HTMLResponse)
async def kontak():
    return load_html("kontak.html")

@app.get("/admin", response_class=HTMLResponse)
async def admin():
    return load_html("admin.html")

# ✅ POST: Kirim form kontak → Simpan & tampilkan pesan_terkirim.html
@app.post("/kontak", response_class=HTMLResponse)
async def kirim_pesan(nama: str = Form(...), email: str = Form(...), pesan: str = Form(...)):
    # Simpan pesan ke list
    pesan_list.append({"nama": nama, "email": email, "pesan": pesan})

    # Tampilkan pesan_terkirim.html
    template_path = HTML_DIR / "pesan_terkirim.html"
    template_content = template_path.read_text(encoding="utf-8")
    template = Template(template_content)
    rendered_html = template.render(nama=nama, email=email, pesan=pesan)
    return HTMLResponse(content=rendered_html, status_code=200)

# ✅ GET: Dashboard admin menampilkan semua pesan
@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard():
    template_path = HTML_DIR / "dashboard_admin.html"
    template_content = template_path.read_text(encoding="utf-8")
    template = Template(template_content)
    rendered_html = template.render(pesan_list=pesan_list)
    return HTMLResponse(content=rendered_html, status_code=200)

# ✅ POST: Login Admin
@app.post("/admin", response_class=HTMLResponse)
async def login_admin(username: str = Form(...), password: str = Form(...)):
    if username == "admin" and password == "admin123":
        return RedirectResponse(url="/dashboard", status_code=302)
    else:
        return HTMLResponse(content="<h2>Login gagal. Username atau password salah.</h2>", status_code=401)

# ✅ API JSON
@app.get("/json", response_class=JSONResponse)
def get_json(name: Optional[str] = Query(default="User")):
    return {"message": f"Halo, {name}! Ini adalah respons dalam format JSON"}

# ✅ API XML
@app.get("/xml", response_class=Response)
def get_xml(name: Optional[str] = Query(default="User")):
    xml_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<response>
    <message>Halo, {name}! Ini adalah respons dalam format XML</message>
</response>"""
    return Response(content=xml_content, media_type="application/xml")
