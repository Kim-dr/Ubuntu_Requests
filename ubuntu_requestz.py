import requests
import os
import hashlib
from urllib.parse import urlparse
from pathlib import Path
import mimetypes

class UbuntuImageFetcher:
    """
    A respectful image fetcher that embodies Ubuntu principles:
    - Community: Connects to the global web
    - Respect: Handles errors gracefully
    - Sharing: Organizes images for later appreciation
    - Practicality: Serves real needs
    """
    
    def __init__(self, directory="Fetched_Images"):
        self.directory = directory
        self.downloaded_hashes = set()
        self._load_existing_hashes()
    
    def _load_existing_hashes(self):
        """Load hashes of existing images to prevent duplicates"""
        if os.path.exists(self.directory):
            for filename in os.listdir(self.directory):
                filepath = os.path.join(self.directory, filename)
                if os.path.isfile(filepath):
                    try:
                        with open(filepath, 'rb') as f:
                            content_hash = hashlib.md5(f.read()).hexdigest()
                            self.downloaded_hashes.add(content_hash)
                    except Exception:
                        continue
    
    def _get_safe_filename(self, url, content_type=None):
        """Extract or generate a safe filename from URL"""
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        
        # If no filename in URL, generate one
        if not filename or '.' not in filename:
            # Try to get extension from content type
            extension = '.jpg'  # default
            if content_type:
                extension = mimetypes.guess_extension(content_type) or '.jpg'
            
            filename = f"image_{hashlib.md5(url.encode()).hexdigest()[:8]}{extension}"
        
        # Sanitize filename for cross-platform compatibility
        filename = "".join(c for c in filename if c.isalnum() or c in '.-_').rstrip()
        
        return filename
    
    def _is_valid_image_response(self, response):
        """Check if response contains a valid image"""
        content_type = response.headers.get('content-type', '').lower()
        
        # Check if it's an image content type
        if not content_type.startswith('image/'):
            return False, f"Content type '{content_type}' is not an image"
        
        # Check content length (avoid extremely large files)
        content_length = response.headers.get('content-length')
        if content_length and int(content_length) > 50 * 1024 * 1024:  # 50MB limit
            return False, "Image too large (>50MB)"
        
        return True, content_type
    
    def _is_duplicate(self, content):
        """Check if image is already downloaded"""
        content_hash = hashlib.md5(content).hexdigest()
        return content_hash in self.downloaded_hashes, content_hash
    
    def fetch_image(self, url):
        """
        Fetch a single image with Ubuntu principles:
        - Respectful error handling
        - Community connection
        - Thoughtful organization
        """
        try:
            print(f"Connecting to: {url}")
            
            # Create directory if it doesn't exist
            os.makedirs(self.directory, exist_ok=True)
            
            # Set respectful headers
            headers = {
                'User-Agent': 'Ubuntu-Image-Fetcher/1.0 (Educational Purpose)',
                'Accept': 'image/*'
            }
            
            # Fetch with timeout and proper error handling
            response = requests.get(url, headers=headers, timeout=10, stream=True)
            response.raise_for_status()
            
            # Validate response
            is_valid, result = self._is_valid_image_response(response)
            if not is_valid:
                print(f"✗ Invalid content: {result}")
                return False
            
            content_type = result
            
            # Download content
            content = response.content
            
            # Check for duplicates
            is_duplicate, content_hash = self._is_duplicate(content)
            if is_duplicate:
                print("✗ Image already exists (duplicate detected)")
                return False
            
            # Generate filename
            filename = self._get_safe_filename(url, content_type)
            filepath = os.path.join(self.directory, filename)
            
            # Handle filename conflicts
            counter = 1
            base_name, ext = os.path.splitext(filename)
            while os.path.exists(filepath):
                filename = f"{base_name}_{counter}{ext}"
                filepath = os.path.join(self.directory, filename)
                counter += 1
            
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(content)
            
            # Remember this image to prevent future duplicates
            self.downloaded_hashes.add(content_hash)
            
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
            print(f"✓ Size: {len(content):,} bytes")
            
            return True
            
        except requests.exceptions.ConnectionError:
            print("✗ Connection error: Unable to reach the server")
        except requests.exceptions.Timeout:
            print("✗ Timeout error: Server took too long to respond")
        except requests.exceptions.HTTPError as e:
            print(f"✗ HTTP error: {e}")
        except requests.exceptions.RequestException as e:
            print(f"✗ Request error: {e}")
        except Exception as e:
            print(f"✗ Unexpected error: {e}")
        
        return False
    
    def fetch_multiple_images(self, urls):
        """Fetch multiple images with progress tracking"""
        successful = 0
        total = len(urls)
        
        print(f"\nFetching {total} images with Ubuntu spirit...")
        print("=" * 50)
        
        for i, url in enumerate(urls, 1):
            print(f"\n[{i}/{total}] Processing:")
            if self.fetch_image(url.strip()):
                successful += 1
        
        print("\n" + "=" * 50)
        print(f"Ubuntu mission complete: {successful}/{total} images successfully gathered")
        return successful


def main():
    """Main function embodying Ubuntu philosophy"""
    print("🌍 Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web")
    print("'I am because we are' - Ubuntu Philosophy")
    print("-" * 50)
    
    fetcher = UbuntuImageFetcher()
    
    while True:
        print("\nChoose your path:")
        print("1. Fetch a single image")
        print("2. Fetch multiple images")
        print("3. Exit gracefully")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            url = input("\nPlease enter the image URL: ").strip()
            if url:
                if fetcher.fetch_image(url):
                    print("\nConnection strengthened. Community enriched. 🌱")
                else:
                    print("\nConnection attempted with respect. Community understanding maintained. 🤝")
        
        elif choice == '2':
            print("\nEnter image URLs (one per line, empty line to finish):")
            urls = []
            while True:
                url = input().strip()
                if not url:
                    break
                urls.append(url)
            
            if urls:
                successful = fetcher.fetch_multiple_images(urls)
                if successful > 0:
                    print(f"\nCommunity enriched with {successful} new images! 🌱")
                else:
                    print("\nConnections attempted with respect. Ubuntu spirit maintained. 🤝")
        
        elif choice == '3':
            print("\n🙏 Thank you for practicing Ubuntu.")
            print("May your connections be strong and your sharing be generous.")
            break
        
        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()

