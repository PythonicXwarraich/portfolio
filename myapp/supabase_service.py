import os
from supabase import create_client, Client

class SupabaseService:
    _instance = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(SupabaseService, cls).__new__(cls)
            url = os.environ.get("SUPABASE_URL")
            key = os.environ.get("SUPABASE_KEY")
            cls._instance.supabase = create_client(url, key)
        return cls._instance
    
    def get_client(self) -> Client:
        return self.supabase
    
    def fetch_all_projects(self):
        response = self.supabase.table('project_detail').select('*').execute()
        return response.data
    
    def fetch_project(self, project_id):
        response = self.supabase.table('project_detail').select('*').eq('id', project_id).execute()
        if response.data:
            return response.data[0]
        return None
    
    def fetch_project_overview_icons(self, project_id):
        response = self.supabase.table('overview_icon').select('*').eq('project_id', project_id).execute()
        return response.data
    
    def fetch_project_key_features(self, project_id):
        response = self.supabase.table('key_feature').select('*').eq('project_id', project_id).execute()
        return response.data
    
    def fetch_feature_items(self, feature_id):
        response = self.supabase.table('key_feature_item').select('*').eq('feature_id', feature_id).execute()
        return response.data
    
    def fetch_project_screenshots(self, project_id):
        response = self.supabase.table('screenshot').select('*').eq('project_id', project_id).execute()
        return response.data
    
    def fetch_screenshot_tags(self, screenshot_id):
        response = self.supabase.table('screenshot_tag').select('*').eq('screenshot_id', screenshot_id).execute()
        return response.data
    
    def fetch_project_technologies(self, project_id):
        response = self.supabase.table('technology').select('*').eq('project_id', project_id).execute()
        return response.data