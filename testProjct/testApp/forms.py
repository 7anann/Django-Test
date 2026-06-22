from .models import Product, UserProfile
from django import forms


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product

        fields = ["name", "price", "description"]

        widgets = {"name": forms.TextInput(attrs={"placeholder": "Enter product name"})}
        labels = {"name": "Product Name", "price": "Selling Price"}

    def clean_price(self):
        price = self.cleaned_data.get("price")

        if price < 5:
            raise forms.ValidationError("The minimun price is $5.00")
        return price

    def clean(self):
        cleaned_data = super().clean()

        name = cleaned_data.get("name")
        price = cleaned_data.get("price")

        if name and price:
            if "Luxury" in name and price < 100:
                raise forms.ValidationError(
                    "Luxury items must have a price of more than 100"
                )
        return cleaned_data


class ProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ["name", "profile_pic"]
