"""
File storage service - supports local and cloud (S3) storage
"""
import os
from pathlib import Path
from typing import BinaryIO, Optional
from dotenv import load_dotenv

load_dotenv()

# Storage configuration
STORAGE_TYPE = os.getenv("STORAGE_TYPE", "local")  # local or s3
LOCAL_UPLOAD_DIR = os.getenv("LOCAL_UPLOAD_DIR", "./uploads")
S3_BUCKET = os.getenv("S3_BUCKET", "")
S3_REGION = os.getenv("S3_REGION", "us-east-1")
AWS_ACCESS_KEY = os.getenv("AWS_ACCESS_KEY_ID", "")
AWS_SECRET_KEY = os.getenv("AWS_SECRET_ACCESS_KEY", "")


class StorageService:
    """Handles file storage operations"""

    def __init__(self):
        self.storage_type = STORAGE_TYPE

        if self.storage_type == "local":
            # Create local upload directory
            Path(LOCAL_UPLOAD_DIR).mkdir(parents=True, exist_ok=True)
            self.upload_dir = LOCAL_UPLOAD_DIR

        elif self.storage_type == "s3":
            # Initialize S3 client (only import if needed)
            try:
                import boto3
                self.s3_client = boto3.client(
                    's3',
                    region_name=S3_REGION,
                    aws_access_key_id=AWS_ACCESS_KEY,
                    aws_secret_access_key=AWS_SECRET_KEY
                )
                self.bucket = S3_BUCKET
            except ImportError:
                print("Warning: boto3 not installed. Install with: pip install boto3")
                self.storage_type = "local"  # Fallback to local

    async def save_file(self, file: BinaryIO, filename: str, user_id: int) -> str:
        """
        Save file to storage and return the file path/key
        
        Args:
            file: File-like object
            filename: Original filename
            user_id: User ID for organizing files
            
        Returns:
            str: File path or S3 key
        """
        # Create unique filename
        safe_filename = f"user_{user_id}/{filename}"

        if self.storage_type == "local":
            # Save to local filesystem
            user_dir = Path(self.upload_dir) / f"user_{user_id}"
            user_dir.mkdir(parents=True, exist_ok=True)

            file_path = user_dir / filename
            with open(file_path, "wb") as f:
                f.write(file)

            return str(file_path)

        elif self.storage_type == "s3":
            # Upload to S3
            self.s3_client.upload_fileobj(
                file,
                self.bucket,
                safe_filename,
                ExtraArgs={'ContentType': 'application/pdf'}
            )
            return safe_filename

    async def get_file(self, file_path: str) -> bytes:
        """
        Retrieve file content from storage
        
        Args:
            file_path: Path or S3 key of the file
            
        Returns:
            bytes: File content
        """
        if self.storage_type == "local":
            with open(file_path, "rb") as f:
                return f.read()

        elif self.storage_type == "s3":
            response = self.s3_client.get_object(Bucket=self.bucket, Key=file_path)
            return response['Body'].read()

    async def delete_file(self, file_path: str) -> bool:
        """
        Delete file from storage
        
        Args:
            file_path: Path or S3 key of the file
            
        Returns:
            bool: Success status
        """
        try:
            if self.storage_type == "local":
                if os.path.exists(file_path):
                    os.remove(file_path)
                    return True
                return False

            elif self.storage_type == "s3":
                self.s3_client.delete_object(Bucket=self.bucket, Key=file_path)
                return True

        except Exception as e:
            print(f"Error deleting file: {e}")
            return False

    def get_file_url(self, file_path: str, expiration: int = 3600) -> Optional[str]:
        """
        Generate a presigned URL for file access (S3 only)
        
        Args:
            file_path: S3 key of the file
            expiration: URL expiration time in seconds
            
        Returns:
            Optional[str]: Presigned URL or None for local storage
        """
        if self.storage_type == "s3":
            url = self.s3_client.generate_presigned_url(
                'get_object',
                Params={'Bucket': self.bucket, 'Key': file_path},
                ExpiresIn=expiration
            )
            return url
        return None


# Global storage service instance
storage_service = StorageService()
