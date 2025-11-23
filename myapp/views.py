from django.shortcuts import render , redirect
from django.contrib import messages


# Create your views here.



def skills(request):
    return render(request, 'skills.html')

def index(request):
    return render(request,'index.html')

def test(request):
    return render(request, 'test.html')

def about (request):
    return render(request , 'about.html')


def projects(request):
    return render(request, 'projects.html')

def detail_project(request):
    return render(request, 'detail_project.html')

def web_scraping_detailpage(request):
    return render(request, 'web_scraping_detailpage.html')

def full_stack(request):
    return render(request, 'full_stack.html')

def furniture(request):
    return render(request, 'frunitureweb.html')

def plazastore(request):
    return render(request, 'plazastore.html')

def karma(request):
    return render(request, 'karmashoes.html')

def cozastore(request):
    return render(request, 'cozastore.html')

def eflyer(request):
    return render(request, 'eflyerstore.html')

def smartwatch(request):
    return render(request, 'smartwatch.html')

def shoppers(request):
    return render(request, 'shoppers.html')

def yaseen(request):
    return render(request, 'yaseen.html')

def abdullah(request):
    return render(request, 'abdullah.html')

def alisher(request):
    return render(request, 'alisher.html')

def muneeb(request):
    return render(request, 'muneeb.html')

def custom_ai(request):
    return render(request, 'custom-ai.html')

def mobileappdev(request):
    return render(request, 'mobileappdev.html')

def programmingproblem(request):
    return render(request, 'programmingproblem.html')

def technicalskill(request):
    return render(request, 'technicalskill.html')

def uiux(request):
    return render(request, 'uiux.html')

def wordpress(request):
    return render(request, 'wordpress.html')

def privacy(request):
    return render(request, 'privacy.html')

def termsofservice(request):
    return render(request, 'termofservice.html')

def cookies(request):
    return render(request, 'cookies.html')




    

from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.conf import settings
from django.contrib import messages
from django.http import JsonResponse
from .forms import ContactForm, BookingForm, VideoCallForm

def contact_view(request):
    # Initialize all forms with None
    contact_form = None
    booking_form = None
    video_form = None
    
    # Check if it's a POST request
    if request.method == 'POST':
        # Determine which form was submitted
        form_type = request.POST.get('form_type', '')
        
        if form_type == 'contact':
            contact_form = ContactForm(request.POST)
            if contact_form.is_valid():
                # Send email
                name = contact_form.cleaned_data['name']
                email = contact_form.cleaned_data['email']
                subject = contact_form.cleaned_data['subject']
                message = contact_form.cleaned_data['message']
                service = contact_form.cleaned_data['service']
                
                email_message = f"""
                New Contact Form Submission:
                
                Name: {name}
                Email: {email}
                Subject: {subject}
                Service: {service}
                Message: 
                {message}
                """
                
                send_mail(
                    f'New Contact Form: {subject}',
                    email_message,
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.ADMIN_EMAIL],
                    fail_silently=False,
                )
                
                messages.success(request, 'Your message has been sent. We will contact you shortly!')
                
                # For AJAX requests, return JSON response
                if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                    return JsonResponse({'status': 'success', 'message': 'Your message has been sent. We will contact you shortly!'})
                
                return redirect('contact')
        
        elif form_type == 'booking':
            booking_form = BookingForm(request.POST)
            if booking_form.is_valid():
                # Send email
                name = booking_form.cleaned_data['name']
                email = booking_form.cleaned_data['email']
                phone = booking_form.cleaned_data['phone']
                meeting_type = booking_form.cleaned_data['meeting_type']
                date = booking_form.cleaned_data['date']
                time = booking_form.cleaned_data['time']
                service = booking_form.cleaned_data['service']
                notes = booking_form.cleaned_data['notes']
                
                email_message = f"""
                New Booking Request:
                
                Name: {name}
                Email: {email}
                Phone: {phone}
                Meeting Type: {meeting_type}
                Date: {date}
                Time: {time}
                Service: {service}
                Notes: 
                {notes}
                """
                
                send_mail(
                    f'New Booking Request from {name}',
                    email_message,
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.ADMIN_EMAIL],
                    fail_silently=False,
                )
                
                messages.success(request, 'Your appointment has been booked. We will confirm shortly!')
                
                # For AJAX requests, return JSON response
                if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                    return JsonResponse({'status': 'success', 'message': 'Your appointment has been booked. We will confirm shortly!'})
                
                return redirect('contact')
        
        elif form_type == 'video':
            video_form = VideoCallForm(request.POST)
            if video_form.is_valid():
                # Send email
                name = video_form.cleaned_data['name']
                email = video_form.cleaned_data['email']
                topic = video_form.cleaned_data['topic']
                date_time = video_form.cleaned_data['date_time']
                platform = video_form.cleaned_data['platform']
                duration = video_form.cleaned_data['duration']
                
                email_message = f"""
                New Video Call Request:
                
                Name: {name}
                Email: {email}
                Topic: {topic}
                Date & Time: {date_time}
                Platform: {platform}
                Duration: {duration} minutes
                """
                
                send_mail(
                    f'New Video Call Request from {name}',
                    email_message,
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.ADMIN_EMAIL],
                    fail_silently=False,
                )
                
                messages.success(request, 'Your video call has been scheduled. We will send you a confirmation email with the meeting details.')
                
                # For AJAX requests, return JSON response
                if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                    return JsonResponse({'status': 'success', 'message': 'Your video call has been scheduled. We will send you a confirmation email with the meeting details.'})
                
                return redirect('contact')
        
        # If form is invalid and this is an AJAX request, return error response
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'status': 'error', 'message': 'Please correct the errors in the form.'})
    
    # For GET requests or invalid form submission, initialize forms that weren't created above
    if contact_form is None:
        contact_form = ContactForm()
    if booking_form is None:
        booking_form = BookingForm()
    if video_form is None:
        video_form = VideoCallForm()
    
    # Render the template with all forms
    context = {
        'contact_form': contact_form,
        'booking_form': booking_form,
        'video_form': video_form,
        'active_tab': request.POST.get('form_type', 'contact')  # Set active tab based on form type
    }
    
    return render(request, 'contact-us.html', context)




from django.shortcuts import render, get_object_or_404
from .models import ProjectDetail

def project_detail(request, project_id):
    project = get_object_or_404(ProjectDetail, id=project_id)
    
    context = {
        'project': project,
        'overview_icons': project.overview_icons.all(),
        'key_features': project.key_features.all(),
        'screenshots': project.screenshots.all(),
        'technologies': project.technologies.all(),
    }
    
    return render(request, 'project_detail.html', context)

# def project_list(request):
#     projects = ProjectDetail.objects.all()
#     return render(request, 'project_list.html', {'projects': projects})

# def home(request):
#     # You could feature the latest project or one marked as featured
#     featured_project = ProjectDetail.objects.first()
#     return render(request, 'home.html', {'featured_project': featured_project})




from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ReviewForm
from .models import Review

def review_form(request):
    stats = {
        'satisfaction': 98,
        'projects': 500,
        'rating': 4.9,
        'support': '24/7'
    }
    
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for your valuable feedback! Your review has been submitted successfully.')
            return redirect('review_form')
    else:
        form = ReviewForm()
    
    return render(request, 'test.html', {
        'form': form,
        'stats': stats
    })

def review_success(request):
    return render(request, 'reviews/success.html')





# views.py
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from openai import OpenAI

# Initialize OpenAI Client with OpenRouter API
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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",
)

# System prompt (same as in your original code)
FASHION_SYSTEM_PROMPT = """Answer for Hi"""  # Your full system prompt here

@csrf_exempt
def chatbot_api(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            user_input = data.get('message', '')
            
            if not user_input:
                return JsonResponse({'error': 'Empty message'}, status=400)
            
            completion = client.chat.completions.create(
                model="deepseek/deepseek-r1:free",
                messages=[
                    {"role": "system", "content": FASHION_SYSTEM_PROMPT},
                    {"role": "user", "content": user_input}
                ],
                temperature=0.7,
                max_tokens=300
            )

            if completion.choices:
                response = completion.choices[0].message.content
                return JsonResponse({'response': response})
            
            return JsonResponse({'error': 'No response from AI'}, status=500)
            
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)