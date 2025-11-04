from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
from .models import Expense
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Pendaftaran berhasil!")
            return redirect('dashboard')
        else:
            messages.error(request, "Pendaftaran gagal. Periksa input Anda.")
    else:
        form = UserCreationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Login berhasil!")
            return redirect('dashboard')
        else:
            messages.error(request, "Login gagal. Periksa username atau password.")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.success(request, "Logout berhasil!")
    return redirect('login')

@login_required
def dashboard(request):
    today = datetime.now().date()
    month_start = today.replace(day=1)
    month_end = (month_start + relativedelta(months=1)) - timedelta(days=1)
    
    # Total pengeluaran
    total_daily = Expense.objects.filter(user=request.user, date=today).aggregate(total=Sum('amount'))['total'] or 0
    total_monthly = Expense.objects.filter(user=request.user, date__range=[month_start, month_end]).aggregate(total=Sum('amount'))['total'] or 0
    
    # Daftar pengeluaran hari ini
    daily_expenses = Expense.objects.filter(user=request.user, date=today).order_by('-id')
    
    # Top 4 categories bulan ini
    top_categories = Expense.objects.filter(
        user=request.user, 
        date__range=[month_start, month_end]
    ).values('category').annotate(
        total=Sum('amount')
    ).order_by('-total')[:4]
    
    # Trend 7 hari terakhir
    seven_days_ago = today - timedelta(days=6)
    trend_data = []
    trend_labels = []
    for i in range(7):
        day = seven_days_ago + timedelta(days=i)
        daily_total = Expense.objects.filter(
            user=request.user, 
            date=day
        ).aggregate(total=Sum('amount'))['total'] or 0
        trend_data.append(float(daily_total))
        trend_labels.append(day.strftime('%d/%m'))
    
    # Progress bulan ini (hitung hari)
    days_in_month = (month_end - month_start).days + 1
    current_day = today.day
    progress_percentage = (current_day / days_in_month) * 100
    
    # Budget contoh (bisa disesuaikan)
    monthly_budget = 5000000  # 5 juta
    budget_percentage = (float(total_monthly) / monthly_budget) * 100 if monthly_budget > 0 else 0
    
    return render(request, 'dashboard.html', {
        'total_daily': total_daily,
        'total_monthly': total_monthly,
        'daily_expenses': daily_expenses,
        'top_categories': top_categories,
        'trend_data': trend_data,
        'trend_labels': trend_labels,
        'progress_percentage': progress_percentage,
        'current_day': current_day,
        'days_in_month': days_in_month,
        'budget_percentage': min(budget_percentage, 100),
        'monthly_budget': monthly_budget,
        'today': today,
    })

@login_required
def add_expense(request):
    if request.method == 'POST':
        try:
            amount = request.POST['amount']
            category = request.POST['category']
            description = request.POST.get('description', '')
            date = request.POST['date']
            Expense.objects.create(
                user=request.user,
                amount=amount,
                category=category,
                description=description,
                date=date
            )
            messages.success(request, "Pengeluaran berhasil ditambahkan!")
            return redirect('dashboard')
        except Exception as e:
            messages.error(request, f"Gagal menambah pengeluaran: {str(e)}")
    return render(request, 'add_expense.html')

@login_required
def daily_summary(request):
    today = datetime.now().date()
    expenses = Expense.objects.filter(user=request.user, date=today)
    total = expenses.aggregate(total=Sum('amount'))['total'] or 0
    return render(request, 'daily.html', {'total': total, 'expenses': expenses})

@login_required
def monthly_summary(request):
    today = datetime.now()
    start_month = today.replace(day=1)
    end_month = (start_month + relativedelta(months=1)) - timedelta(days=1)
    total_monthly = Expense.objects.filter(
        user=request.user, date__range=[start_month, end_month]
    ).aggregate(total=Sum('amount'))['total'] or 0
    
    categories = Expense.objects.filter(
        user=request.user, date__range=[start_month, end_month]
    ).values('category').annotate(total=Sum('amount')).order_by('-total')
    
    return render(request, 'monthly.html', {
        'total_monthly': total_monthly,
        'categories': categories
    })