import cloudinary
import cloudinary.uploader
import cloudinary.api
from django.conf import settings

# Configure Cloudinary
cloudinary.config( 
  cloud_name = settings.CLOUDINARY_CLOUD_NAME, 
  api_key = settings.CLOUDINARY_API_KEY, 
  api_secret = settings.CLOUDINARY_API_SECRET,
  secure = True
)

class CloudinaryService:
    @staticmethod
    def upload_image(file, folder="eflyer"):
        """Upload an image to Cloudinary"""
        result = cloudinary.uploader.upload(
            file,
            folder=folder,
            resource_type="image"
        )
        return result['public_id']
    
    @staticmethod
    def get_image_url(public_id, transformation=None):
        """Get URL for an image with optional transformations"""
        options = {}
        if transformation:
            options['transformation'] = transformation
        
        url = cloudinary.CloudinaryImage(public_id).build_url(**options)
        return url
    
    @staticmethod
    def delete_image(public_id):
        """Delete an image from Cloudinary"""
        result = cloudinary.uploader.destroy(public_id)
        return result