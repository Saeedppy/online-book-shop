from django import forms
from account_module.models import User


class EditProfileModelForm(forms.ModelForm):
    class Meta:
        model = User
        fields = {'first_name','last_name','avatar'}
        

class ChangePasswordForm(forms.Form):
    current_password = forms.CharField(
        widget=forms.PasswordInput(),
        label="رمز عبور"
        )
    new_password = forms.CharField(
        widget=forms.PasswordInput(),
        label="رمز عبور جدید",
        )
    confirm_new_password = forms.CharField(
        widget=forms.PasswordInput(),
        label="تکرار رمز عبور جدید",
    )


    








