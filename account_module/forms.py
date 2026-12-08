from django import forms
from django.core.exceptions import ValidationError



class RegisterForm(forms.Form):
    email = forms.EmailField(
        label='ایمیل',
        widget=forms.EmailInput()
    )
    password = forms.CharField(
        label='پسورد',
        widget=forms.PasswordInput()
    )
    confirm_password = forms.CharField(
        label='تکرار پسورد',
        widget=forms.PasswordInput()
    )
    def clean_confirm_password(self):
        password = self.cleaned_data.get('password')
        confirm_password = self.cleaned_data.get('confirm_password')
        if password == confirm_password:
            return confirm_password
        else:
            raise ValidationError('رمز عبور و تکرار رمز عبور مغایرت دارد')


class LoginForm(forms.Form):
    email = forms.EmailField(
        label='ایمیل',
        widget=forms.EmailInput()
    )
    password = forms.CharField(
        label='رمز عبور',
        widget=forms.PasswordInput()
    )


class ForgetForm(forms.Form):
    email = forms.EmailField(
        label="ایمیل",
        widget = forms.EmailInput()
    )


class ResetForm(forms.Form):
    password = forms.CharField(
        label="رمز عبور",
        widget= forms.PasswordInput()
    )
    confirm_password = forms.CharField(
        label="تکرار رمز عبور ",
        widget= forms.PasswordInput()
    )