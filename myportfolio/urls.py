"""
URL configuration for myportfolio project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from myapp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('skills/', skills, name='skills_page'),
    path('', index, name='index'),
    path('test/', test, name='test'),
    path('about/', about , name='about'),
    path('contact-us/', contact_view, name='contact'),
    path('projects/', projects, name='projects'),
    path('detail_project/', detail_project, name='detail_project'),
    path('web_scraping/', web_scraping_detailpage, name= 'web_scraping_detailpage'),
    path('full_stack/', full_stack, name = 'full_stack'),
    path('custom_ai/', custom_ai, name = 'custom_ai'),
    path('mobileappdev/', mobileappdev, name = 'mobileappdev'),
    path('programmingproblem/', programmingproblem, name = 'programmingproblem'),
    path('technicalskill/', technicalskill, name = 'technicalskill'),
    path('uiux/', uiux, name = 'uiux'),
    path('wordpress/', wordpress, name = 'wordpress'),
    path('furniture/', furniture, name = 'furniture'),
    path('plazastore/', plazastore, name = 'plazastore'),
    path('karma/', karma, name = 'karma'),
    path('cozastore/', cozastore, name = 'cozastore'),
    path('eflyer/', eflyer, name = 'eflyer'),
    path('smartwatch/', smartwatch, name = 'smartwatch'),
    path('shoppers/', shoppers, name = 'shoppers'),
    path('yaseen/', yaseen, name = 'yaseen'),
    path('abdullah/', abdullah, name = 'abdullah'),
    path('alisher/', alisher, name = 'alisher'),
    path('muneeb/', muneeb, name = 'muneeb'),
    path('cookies/', cookies, name = 'cookies'),
    path('privacy/', privacy, name = 'privacy'),
    path('termsofservice/', termsofservice, name = 'termsofservice'),
    path('project/<int:project_id>/', project_detail, name = 'project_detail'),
    path('review_form', review_form, name='review_form'),
    path('success/', review_success, name='review_success'),
    path('chatbot-api/', chatbot_api, name='chatbot_api'),
    
]
