import re

from django import forms
from .models import ContactMessage, LionCupSignup


class ContactForm(forms.ModelForm):
    """聯絡表單"""
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '您的姓名',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': '您的 Email',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '聯絡電話（選填）',
            }),
            'subject': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '主旨',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': '請輸入您的訊息...',
                'rows': 5,
            }),
        }


class CertificateSearchForm(forms.Form):
    """證書查詢表單"""
    certificate_id = forms.CharField(
        max_length=50,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': '請輸入證書查詢碼',
            'id': 'certificate-id-input',
        }),
        label='證書查詢碼',
    )


class LionCupSignupForm(forms.ModelForm):
    """大獅盃 Landing Page 報名表單"""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['student_grade'].choices = [
            (value, label) for value, label in self.fields['student_grade'].choices if value != ''
        ]
        self.fields['preferred_group'].choices = [
            (value, label) for value, label in self.fields['preferred_group'].choices if value != ''
        ]

    class Meta:
        model = LionCupSignup
        fields = [
            'parent_name',
            'parent_phone',
            'parent_email',
            'student_name',
            'student_grade',
            'preferred_group',
            'note',
        ]
        widgets = {
            'parent_name': forms.TextInput(attrs={
                'class': 'lion-form__input',
                'placeholder': '請輸入家長姓名',
            }),
            'parent_phone': forms.TextInput(attrs={
                'class': 'lion-form__input',
                'placeholder': '請輸入家長手機',
            }),
            'parent_email': forms.EmailInput(attrs={
                'class': 'lion-form__input',
                'placeholder': '請輸入家長信箱',
            }),
            'student_name': forms.TextInput(attrs={
                'class': 'lion-form__input',
                'placeholder': '請輸入孩子姓名',
            }),
            'student_grade': forms.Select(attrs={
                'class': 'lion-form__input',
            }),
            'preferred_group': forms.Select(attrs={
                'class': 'lion-form__input',
            }),
            'note': forms.Textarea(attrs={
                'class': 'lion-form__input lion-form__textarea',
                'placeholder': '其他需要補充的資訊（選填）',
                'rows': 3,
            }),
        }
        labels = {
            'parent_name': '家長姓名',
            'parent_phone': '家長手機',
            'parent_email': '家長信箱',
            'student_name': '孩子姓名',
            'student_grade': '孩子年級',
            'preferred_group': '參賽組別',
            'note': '備註',
        }

    def clean_parent_name(self):
        value = (self.cleaned_data.get('parent_name') or '').strip()
        if not value:
            raise forms.ValidationError('請輸入家長姓名。')
        return value

    def clean_student_name(self):
        value = (self.cleaned_data.get('student_name') or '').strip()
        if not value:
            raise forms.ValidationError('請輸入孩子姓名。')
        return value

    def clean_parent_phone(self):
        value = (self.cleaned_data.get('parent_phone') or '').strip()
        if not value:
            raise forms.ValidationError('請輸入家長手機。')
        normalized = re.sub(r'[^0-9+]', '', value)
        if not re.fullmatch(r'(\+8869\d{8}|09\d{8})', normalized):
            raise forms.ValidationError('手機格式錯誤，請輸入 09xxxxxxxx 或 +8869xxxxxxxx。')
        return value

    def clean_parent_email(self):
        value = (self.cleaned_data.get('parent_email') or '').strip()
        if not value:
            raise forms.ValidationError('請輸入家長信箱。')
        return value
