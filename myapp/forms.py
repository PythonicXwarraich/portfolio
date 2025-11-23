from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    subject = forms.CharField(max_length=200, required=True)
    message = forms.CharField(widget=forms.Textarea, required=True)
    service = forms.ChoiceField(choices=[
        ('web', 'Web Development'),
        ('ai', 'AI Solutions'),
        ('mobile', 'Mobile Apps'),
        ('scraping', 'Web Scraping'),
        ('chatbot', 'Chatbots'),
        ('other', 'Other')
    ], required=True)

class BookingForm(forms.Form):
    name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    phone = forms.CharField(max_length=20, required=True)
    meeting_type = forms.ChoiceField(choices=[
        ('in-person', 'In-person Meeting'),
        ('video', 'Video Call'),
        ('phone', 'Phone Call')
    ], required=True)
    date = forms.DateField(required=True, widget=forms.DateInput(attrs={'type': 'date'}))
    time = forms.TimeField(required=True, widget=forms.TimeInput(attrs={'type': 'time'}))
    service = forms.ChoiceField(choices=[
        ('web', 'Web Development'),
        ('ai', 'AI Solutions'),
        ('mobile', 'Mobile Apps'),
        ('scraping', 'Web Scraping'),
        ('chatbot', 'Chatbots'),
        ('other', 'Other')
    ], required=True)
    notes = forms.CharField(widget=forms.Textarea, required=False)

class VideoCallForm(forms.Form):
    name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=True)
    topic = forms.CharField(widget=forms.Textarea, required=True)
    date_time = forms.DateTimeField(
        required=True, 
        widget=forms.DateTimeInput(attrs={'type': 'datetime-local'})
    )
    platform = forms.ChoiceField(choices=[
        ('zoom', 'Zoom'),
        ('google-meet', 'Google Meet')
    ], required=True)
    duration = forms.IntegerField(
        required=True,
        min_value=15,
        max_value=120,
        initial=30,
        widget=forms.NumberInput(attrs={'min': 15, 'max': 120, 'step': 15})
    )




from django import forms
from django.forms import inlineformset_factory
from .models import (
    ProjectDetail, 
    OverviewIcon, 
    KeyFeature, 
    KeyFeatureItem, 
    Screenshot, 
    ScreenshotTag, 
    Technology
)

class ProjectDetailForm(forms.ModelForm):
    class Meta:
        model = ProjectDetail
        fields = ['title', 'short_description', 'live_link', 'main_image']
        widgets = {
            'short_description': forms.Textarea(attrs={'rows': 3}),
        }

class OverviewIconForm(forms.ModelForm):
    class Meta:
        model = OverviewIcon
        fields = ['icon_class', 'title', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 2}),
        }

class KeyFeatureForm(forms.ModelForm):
    class Meta:
        model = KeyFeature
        fields = ['icon_class', 'icon_gradient_from', 'icon_gradient_to', 'title', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }

class KeyFeatureItemForm(forms.ModelForm):
    class Meta:
        model = KeyFeatureItem
        fields = ['item_text']

class ScreenshotForm(forms.ModelForm):
    class Meta:
        model = Screenshot
        fields = ['image', 'title', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 2}),
        }

class ScreenshotTagForm(forms.ModelForm):
    class Meta:
        model = ScreenshotTag
        fields = ['tag_text', 'tag_color']

class TechnologyForm(forms.ModelForm):
    class Meta:
        model = Technology
        fields = ['icon_class', 'title', 'description', 'icon_color']

# Create formsets for inline forms
OverviewIconFormSet = inlineformset_factory(
    ProjectDetail, OverviewIcon, form=OverviewIconForm, extra=4, max_num=4, can_delete=True
)

KeyFeatureFormSet = inlineformset_factory(
    ProjectDetail, KeyFeature, form=KeyFeatureForm, extra=3, max_num=3, can_delete=True
)

KeyFeatureItemFormSet = inlineformset_factory(
    KeyFeature, KeyFeatureItem, form=KeyFeatureItemForm, extra=4, max_num=4, can_delete=True
)

ScreenshotFormSet = inlineformset_factory(
    ProjectDetail, Screenshot, form=ScreenshotForm, extra=3, max_num=3, can_delete=True
)

ScreenshotTagFormSet = inlineformset_factory(
    Screenshot, ScreenshotTag, form=ScreenshotTagForm, extra=2, max_num=3, can_delete=True
)

TechnologyFormSet = inlineformset_factory(
    ProjectDetail, Technology, form=TechnologyForm, extra=8, max_num=8, can_delete=True
)





from django import forms
from .models import Review

class ReviewForm(forms.ModelForm):
    EXCELLENCE_OPTIONS = [
        ('communication', 'Clear Communication'),
        ('deadlines', 'Meeting Deadlines'),
        ('technical', 'Technical Quality'),
        ('design', 'Creative Design'),
        ('problem_solving', 'Problem Solving'),
        ('support', 'Post-Launch Support'),
        ('budget', 'Budget Management'),
        ('requirements', 'Understanding Requirements'),
    ]
    
    ADDITIONAL_OPTIONS = [
        ('permission', 'Permission to use this review on our website'),
        ('follow_up', 'Open to follow-up questions'),
        ('collaboration', 'Interested in future collaborations'),
        ('recommend', 'Would recommend to others'),
    ]
    
    excellence_options = forms.MultipleChoiceField(
        choices=EXCELLENCE_OPTIONS,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    
    additional_options = forms.MultipleChoiceField(
        choices=ADDITIONAL_OPTIONS,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    
    class Meta:
        model = Review
        fields = '__all__'
        widgets = {
            'written_review': forms.Textarea(attrs={'rows': 6}),
            'areas_for_improvement': forms.Textarea(attrs={'rows': 6}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Tailwind classes to form fields
        for field in self.fields:
            if field not in ['excellence_options', 'additional_options']:
                self.fields[field].widget.attrs.update({
                    'class': 'form-input w-full px-4 py-3 rounded-lg text-white placeholder-gray-500 focus:outline-none'
                })
        
        # Specific field adjustments
        self.fields['project_type'].widget.attrs.update({
            'class': 'form-input w-full px-4 py-3 rounded-lg text-white focus:outline-none'
        })

    def save(self, commit=True):
        instance = super().save(commit=False)
        instance.excellence_options = self.cleaned_data.get('excellence_options', [])
        instance.additional_options = self.cleaned_data.get('additional_options', [])
        if commit:
            instance.save()
        return instance