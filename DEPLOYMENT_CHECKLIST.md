# ✅ Checklist Deploy Sanguku ke PythonAnywhere

## Persiapan Lokal
- [ ] Test aplikasi lokal (python manage.py runserver)
- [ ] Update requirements.txt jika ada dependency baru
- [ ] Commit semua perubahan ke Git (opsional)
- [ ] Push ke GitHub (opsional)

## Di PythonAnywhere

### 1️⃣ Upload Project
- [ ] Buka Bash Console
- [ ] Clone dari GitHub: `git clone https://github.com/USERNAME/sanguku.git`
- [ ] ATAU upload manual via Files tab ke `/home/damargalihh/sanguku/`

### 2️⃣ Setup Environment
```bash
cd /home/damargalihh/sanguku
python3.10 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```
- [ ] Virtual environment dibuat
- [ ] Dependencies terinstall

### 3️⃣ Configure Settings
Edit `sanguku/settings.py`:
```python
DEBUG = False
ALLOWED_HOSTS = ['damargalihh.pythonanywhere.com', 'localhost']
```
- [ ] DEBUG = False
- [ ] ALLOWED_HOSTS sudah benar

### 4️⃣ Static & Database
```bash
python manage.py collectstatic --noinput
python manage.py migrate
python manage.py createsuperuser
```
- [ ] Static files collected
- [ ] Database migrated
- [ ] Superuser created

### 5️⃣ Web App Configuration
Di Dashboard → Web → Add New Web App:
- [ ] Manual configuration dipilih
- [ ] Python 3.10 dipilih

### 6️⃣ WSGI Configuration
Edit WSGI file (klik link di Web tab):
- [ ] Copy isi dari `wsgi_pythonanywhere.py`
- [ ] Path project benar: `/home/damargalihh/sanguku`
- [ ] Path venv benar: `/home/damargalihh/sanguku/venv`
- [ ] File disimpan

### 7️⃣ Virtual Environment Path
Di Web tab, section Virtualenv:
- [ ] Enter path: `/home/damargalihh/sanguku/venv`

### 8️⃣ Static Files Mapping
Di Web tab, section Static files, tambahkan:

**Mapping 1:**
- URL: `/static/`
- Directory: `/home/damargalihh/sanguku/staticfiles`
- [ ] Ditambahkan

**Mapping 2:**
- URL: `/admin/`
- Directory: `/home/damargalihh/sanguku/venv/lib/python3.10/site-packages/django/contrib/admin/static/admin`
- [ ] Ditambahkan (opsional, untuk admin style)

### 9️⃣ Reload & Test
- [ ] Klik tombol hijau "Reload damargalihh.pythonanywhere.com"
- [ ] Buka https://damargalihh.pythonanywhere.com
- [ ] Test login
- [ ] Test tambah pengeluaran
- [ ] Test admin panel (/admin)

## 🐛 Jika Ada Error

### Check Error Log
Di Web tab → Log files → Error log
- [ ] Baca error message
- [ ] Fix sesuai error

### Common Issues:
**DisallowedHost Error:**
```bash
nano sanguku/settings.py
# Tambahkan domain ke ALLOWED_HOSTS
```

**Static Files Error:**
```bash
python manage.py collectstatic --noinput
# Reload web app
```

**Database Error:**
```bash
python manage.py migrate
```

## 🔄 Update di Kemudian Hari

```bash
cd /home/damargalihh/sanguku
source venv/bin/activate
git pull origin main  # jika pakai git
pip install -r requirements.txt
python manage.py collectstatic --noinput
python manage.py migrate
# Reload di Web tab
```

## ✅ Deployment Selesai!

Website: https://damargalihh.pythonanywhere.com
Admin: https://damargalihh.pythonanywhere.com/admin

---
Made with ❤️ by Damargalih
