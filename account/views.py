# accounts/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from .models import PasswordResetToken
from .mailersend import send_email
import uuid
from django.utils import timezone

def login_view(request):
    if request.method == 'POST':
        username_or_email = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username_or_email, password=password)

        if not user:
            try:
                user_obj = User.objects.get(email=username_or_email)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                user = None

        if user:
            login(request, user)
            return redirect('index')
        else:
            return render(request, 'account/login.html', {'error': 'نام کاربری یا رمز عبور اشتباه است.'})

    return render(request, 'account/login.html')



def signup_view(request):
    if request.method == 'POST':
        fullname = request.POST.get('fullname', '').strip()
        email = request.POST.get('email', '').strip()
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        password_confirm = request.POST.get('password_confirm', '')

        if password != password_confirm:
            return render(request, 'account/signup.html', {'signup_error': 'رمز عبور و تکرار آن مطابقت ندارند.'})

        if User.objects.filter(email=email).exists():
            return render(request, 'account/signup.html', {'signup_error': 'این ایمیل قبلاً ثبت شده است.'})

        if not username:
            base_username = email.split('@')[0]
            username = base_username
            counter = 1
            while User.objects.filter(username=username).exists():
                username = f"{base_username}_{counter}"
                counter += 1

        try:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password,
                first_name=fullname
            )
            login(request, user)
            return redirect('index')
        except Exception as e:
            return render(request, 'account/signup.html', {'signup_error': f'خطا در ثبت‌نام: {str(e)}'})

    return render(request, 'account/signup.html')


def password_reset_view(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        try:
            user = User.objects.get(email=email)
            token = PasswordResetToken.objects.create(user=user)
            reset_link = request.build_absolute_uri(f'/account/reset-confirm/{token.token}/')

            html = f"""
            <h2>بازیابی رمز عبور</h2>
            <p>برای بازیابی رمز عبور روی لینک زیر کلیک کنید:</p>
            <a href="{reset_link}">{reset_link}</a>
            """
            status, result = send_email(email, "بازیابی رمز عبور", html)

            if status in [200, 202]:
                return render(request, 'account/password_reset.html', {'success': 'لینک بازیابی به ایمیل شما ارسال شد.'})
            else:
                return render(request, 'account/password_reset.html', {'error': result.get('message', 'خطا در ارسال ایمیل')})

        except User.DoesNotExist:
            return render(request, 'account/password_reset.html', {'error': 'ایمیل یافت نشد.'})

    return render(request, 'account/password_reset.html')



def password_reset_confirm_view(request, token):
    try:
        reset_token = PasswordResetToken.objects.get(token=token)
        if not reset_token.is_valid():
            reset_token.delete()
            return render(request, 'account/password_reset_confirm.html', {'error': 'توکن منقضی شده است.'})

        if request.method == 'POST':
            password = request.POST.get('new_password', '')
            password_confirm = request.POST.get('confirm_password', '')

            if password != password_confirm:
                return render(request, 'account/password_reset_confirm.html', {'error': 'رمز عبور و تکرار آن مطابقت ندارند.'})

            user = reset_token.user
            user.set_password(password)
            user.save()

            reset_token.delete()
            return redirect('login')

        return render(request, 'account/password_reset_confirm.html')

    except PasswordResetToken.DoesNotExist:
        return render(request, 'account/password_reset_confirm.html', {'error': 'توکن نامعتبر است.'})
