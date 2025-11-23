# utils/supabase.py
from supabase import create_client
from django.conf import settings

def get_supabase_client():
    url = settings.SUPABASE_URL
    key = settings.SUPABASE_KEY
    return create_client(url, key)