# 🚀 Deploy Django Sanguku ke PythonAnywhere

## 📌 Persiapan

### 1. Upload Project ke GitHub (Opsional tapi Direkomendasikan)

```bash
# Di lokal (D:\sanguku)
git init
git add .
git commit -m "Initial commit - Sanguku expense tracker"
git branch -M main
git remote add origin https://github.com/damargalihh/sanguku.git
git push -u origin main
```

---

## 🌐 Langkah Deploy ke PythonAnywhere

### 1. Daftar/Login ke PythonAnywhere
- Buka: https://www.pythonanywhere.com
- Buat akun gratis atau login
- Username Anda: `damargalihh`

---

### 2. Buka Bash Console
Di dashboard PythonAnywhere:
- Klik **"Consoles"** → **"Bash"**

---

### 3. Clone Project dari GitHub (Jika Pakai Git)

```bash
# Di PythonAnywhere Bash Console
git clone https://github.com/USERNAME/sanguku.git
cd sanguku
```

**ATAU Upload Manual:**
- Klik **"Files"** → Upload folder `sanguku` secara manual
- Path akan jadi: `/home/damargalihh/sanguku/`

---

### 4. Buat Virtual Environment

```bash
# Di PythonAnywhere Bash Console
cd /home/damargalihh/sanguku
python3.10 -m venv venv
source venv/bin/activate
```

---

### 5. Install Dependencies

```bash
# Pastikan venv aktif (ada tulisan (venv) di prompt)
pip install --upgrade pip
pip install -r requirements.txt
```

---

### 6. Update Settings untuk Production

Edit file `sanguku/settings.py` di PythonAnywhere:

```bash
# Buka editor
nano sanguku/settings.py
```

**Ubah bagian berikut:**

```python
# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = False  # Ubah dari True ke False

ALLOWED_HOSTS = ['damargalihh.pythonanywhere.com', 'localhost', '127.0.0.1']

# Static files (sudah benar dengan whitenoise)
STATIC_URL = '/static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [BASE_DIR / 'static']
```

Simpan: **Ctrl+O** → Enter → **Ctrl+X**

---

### 7. Collect Static Files

```bash
# Kumpulkan semua file static
python manage.py collectstatic --noinput
```

---

### 8. Migrate Database

```bash
# Jalankan migrasi
python manage.py migrate
```

---

### 9. Buat Superuser

```bash
# Buat admin untuk production
python manage.py createsuperuser
# Username: admin
# Email: admin@sanguku.com
# Password: [buat password baru yang kuat]
```

---

### 10. Setup Web App di PythonAnywhere

1. **Klik "Web"** di dashboard
2. **Add a new web app**
3. Pilih **"Manual configuration"** (JANGAN Django wizard)
4. Pilih **Python 3.10**

---

### 11. Konfigurasi WSGI File

Di halaman Web App, scroll ke **"Code"** section:

**Klik "WSGI configuration file"** (contoh: `/var/www/damargalihh_pythonanywhere_com_wsgi.py`)

**Hapus semua isi dan ganti dengan:**

```python
import os
import sys

# Path ke project Django
path = '/home/damargalihh/sanguku'
if path not in sys.path:
    sys.path.insert(0, path)

# Set Django settings module
os.environ['DJANGO_SETTINGS_MODULE'] = 'sanguku.settings'

# Activate virtual environment
activate_this = '/home/damargalihh/sanguku/venv/bin/activate_this.py'
with open(activate_this) as file_:
    exec(file_.read(), dict(__file__=activate_this))

# Import Django WSGI application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

Simpan file.

---

### 12. Konfigurasi Virtual Environment

Di halaman Web App, scroll ke **"Virtualenv"** section:

**Enter path:** `/home/damargalihh/sanguku/venv`

---

### 13. Konfigurasi Static Files

Di halaman Web App, scroll ke **"Static files"** section:

**Tambahkan mapping:**

| URL          | Directory                                    |
|--------------|----------------------------------------------|
| /static/     | /home/damargalihh/sanguku/staticfiles        |
| /admin/      | /home/damargalihh/sanguku/venv/lib/python3.10/site-packages/django/contrib/admin/static/admin |

---

### 14. Reload Web App

**Klik tombol hijau "Reload damargalihh.pythonanywhere.com"** di bagian atas halaman.

---

## ✅ Testing

Buka browser dan akses:
- **Website:** https://damargalihh.pythonanywhere.com
- **Admin:** https://damargalihh.pythonanywhere.com/admin

---

## 🔧 Troubleshooting

### Error "DisallowedHost"
```bash
# Edit settings.py
nano sanguku/settings.py
# Tambahkan domain ke ALLOWED_HOSTS
ALLOWED_HOSTS = ['damargalihh.pythonanywhere.com']
```

### Static Files Tidak Muncul
```bash
# Collect ulang
python manage.py collectstatic --noinput
# Reload web app di dashboard
```

### Database Error
```bash
# Pastikan migrasi sudah dijalankan
python manage.py migrate
```

### Melihat Error Log
Di PythonAnywhere dashboard:
- Klik **"Web"**
- Scroll ke **"Log files"**
- Buka **"Error log"** untuk lihat error detail

---

## 🔄 Update Aplikasi

Setiap kali ada perubahan:

```bash
# SSH/Bash Console PythonAnywhere
cd /home/damargalihh/sanguku
source venv/bin/activate

# Jika pakai Git
git pull origin main

# Atau upload file manual via Files tab

# Update dependencies (jika ada perubahan)
pip install -r requirements.txt

# Collect static files
python manage.py collectstatic --noinput

# Migrate database (jika ada perubahan model)
python manage.py migrate

# Reload web app
# Klik tombol "Reload" di Web tab
```

---

## 📝 Catatan Penting

1. **Free Account Limitation:**
   - 1 web app
   - Limited CPU time
   - App sleep setelah 3 bulan tidak diakses
   - Perlu login dan reload manual

2. **Database:**
   - SQLite bisa dipakai untuk production kecil
   - Untuk production besar, upgrade ke MySQL (berbayar)

3. **Secret Key:**
   - Untuk production serius, gunakan environment variable
   - Jangan commit `SECRET_KEY` ke GitHub

4. **Backup Database:**
   ```bash
   # Download db.sqlite3 dari Files tab secara berkala
   ```

---

## 🎉 Selesai!

Aplikasi Sanguku sudah live di:
**https://damargalihh.pythonanywhere.com**

Made with ❤️ by Damargalih
