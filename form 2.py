from django import  forms

class AddTabletForm(forms.Form):
    tabletname =  forms.CharField(
        label='Vegetable Name ',
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'placeholder':'Enter Vegetable Name',                
                'autocomplete':'off'

            }
        )
    )
    company =  forms.CharField(
        label='City Name ',
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'placeholder':'Enter City Name',
                'autocomplete':'off'

            }
        )
    )
    cost =  forms.CharField(
        label='Enter Cost ',
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'placeholder':'Enter Cost',
                'autocomplete':'off'

            }
        )
    )
    expirydate =  forms.CharField(
        label='Purchase Date ',
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'placeholder':'Enter Purchase Date',
                'autocomplete':'off'

            }
        )
    )
    batchnumber =  forms.CharField(
        label='Lot Number ',
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'placeholder':'Enter Lot Number',
                'autocomplete':'off'

            }
        )
    )    
class RegisterForm(forms.Form):
    first_name =  forms.CharField(
        label='First name ',
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'placeholder':'Enter your First name',
                'autocomplete':'off'

            }
        )
    )
    last_name = forms.CharField(
        label='Last name ',
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'placeholder':'Enter your Last name',
                'autocomplete':'off'
            }
        )
    )
    GENDER_CHOICE = (
        ('male', 'Male'),
        ('female', 'Female')
    )
    gender = forms.ChoiceField(
        widget=forms.RadioSelect(),
        choices=GENDER_CHOICE
    )
    username = forms.CharField(
        label='User name ',
        widget=forms.TextInput(
            attrs={
                'class':'form-control',
                'placeholder':'Enter your user name',
                                'autocomplete':'off'

            }
        )
    )
    password1 = forms.CharField(
        label='Password ',
        widget=forms.PasswordInput(
            attrs={
                'class':'form-control',
                'placeholder':'Enter your password',
                'autocomplete':'off'

            }
        )
    )
    password2 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(
            attrs={
                'class':'form-control',
                'placeholder':'Re-enter your password',
                'autocomplete':'off'
            }
        )
    )
    email = forms.EmailField(
        label='Email-id',
        widget=forms.EmailInput(
            attrs={
                'class':'form-control',
                'placeholder':'Enter your email id',
        
                'autocomplete':'off'
            }
        )
    )
    mobile = forms.IntegerField(
        label='Mobile ',
        widget=forms.NumberInput(
            attrs={
                'class':'form-control',
                'placeholder':'Enter your mobile number',
                'autocomplete':'off'
            }
        )
    )
    dob = forms.CharField(
        label='Home/Office Address',
        widget=forms.Textarea(
            attrs={
                'class':'form-control',
                'placeholder':'Enter your Deliver Address',
                'autocomplete':'off',
                'rows':'2',
                'required':'required'
            }
        )
    )

class LoginForm(forms.Form):
    username = forms.CharField(
        label='User name ',
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter your user name',
                'required' : 'required',
                'autofocus' : "on",
                'autocomplete' : "off",
            }
        )
    )
    password1 = forms.CharField(
        label='Password ',
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter your password',
                                'autocomplete':'off'

            }
        )
    )

class ContactForm(forms.Form):
    name = forms.CharField(
        label="Name",
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder':'Enter your name',
                                'autocomplete':'off'

            }
        )
    )
    
    GENDER_CHOICE = (
        ('male', 'Male'),
        ('female', 'Female')
    )
    gender = forms.ChoiceField(
        widget=forms.RadioSelect(),
        choices=GENDER_CHOICE
    )
    email = forms.EmailField(
        label='Email-id',
        widget=forms.EmailInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email id',
                                'autocomplete':'off'

            }
        )
    )
    mobile = forms.IntegerField(
        label='Mobile ',
        widget=forms.NumberInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter your mobile number',
                                'autocomplete':'off'

            }
        )
    )
    about = forms.CharField(
        label='About you',
        widget=forms.Textarea(
            attrs={
                'class': 'form-control',
                'placeholder': 'Some thing about you....',
                                'autocomplete':'off'

            }
        )
    )

class PasswordForm(forms.Form):
    username = forms.CharField(
        label='User name',
        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter your user name',
                                'autocomplete':'off'

            }
        )
    )
    password1 = forms.CharField(
        label='Password',
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter your password',
                                'autocomplete':'off'

            }
        )
    )
    password2 = forms.CharField(
        label='Re-type Password',
        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 're-enter your password',
                                'autocomplete':'off'

            }
        )
    )