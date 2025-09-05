# Ubuntu Image Fetcher Assignment Guide

## 🌍 Understanding the Ubuntu Philosophy

**Ubuntu** - *"I am because we are"* - emphasizes that our humanity is interconnected. In coding, this means:
- **Community**: Connect respectfully to shared resources
- **Respect**: Handle failures gracefully without harm
- **Sharing**: Organize resources for others to benefit
- **Practicality**: Build tools that serve real needs

## 📋 Step-by-Step Implementation

### Step 1: Basic Structure
Start with the core imports and directory setup:
```python
import requests
import os
from urllib.parse import urlparse
```

### Step 2: Core Requirements Implementation

1. **User Input**: Prompt for URL
2. **Directory Creation**: Use `os.makedirs("Fetched_Images", exist_ok=True)`
3. **Image Fetching**: Use `requests.get()` with proper headers
4. **Error Handling**: Wrap in try-except blocks
5. **File Saving**: Write binary content to file

### Step 3: Enhanced Features (Challenge Questions)

#### Multiple URLs Support
```python
def fetch_multiple_images(self, urls):
    for url in urls:
        self.fetch_image(url)
```

#### Duplicate Prevention
- Use MD5 hashing to identify duplicate content
- Maintain a set of downloaded file hashes
- Check before saving new images

#### Security Precautions
- Validate content type (must be image/*)
- Set file size limits (e.g., 50MB max)
- Sanitize filenames for cross-platform compatibility
- Use proper User-Agent headers
- Set reasonable timeouts

#### Important HTTP Headers to Check
- `Content-Type`: Ensure it's an image
- `Content-Length`: Check file size before download
- `Content-Disposition`: May contain filename
- `Last-Modified`: For caching decisions

## 🛠️ Setting Up Your Development Environment

### Prerequisites
```bash
pip install requests
```

### GitHub Repository Setup
1. Create new repository: "Ubuntu_Requests"
2. Initialize with README
3. Add your Python script
4. Include requirements.txt:
   ```
   requests>=2.28.0
   ```

## 🧪 Testing Your Implementation

### Test URLs (Safe for Testing)
```
https://httpbin.org/image/png
https://httpbin.org/image/jpeg
https://picsum.photos/200/300
```

### Error Testing
- Invalid URLs
- Non-image content
- Network timeouts
- Large files

## 🌟 Ubuntu Principles in Code

### Community Connection
- Respectful User-Agent headers
- Proper HTTP methods
- Timeout handling

### Respectful Error Handling
```python
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
except requests.exceptions.ConnectionError:
    print("✗ Connection error: Unable to reach server")
except requests.exceptions.HTTPError as e:
    print(f"✗ HTTP error: {e}")
```

### Organization for Sharing
- Clear directory structure
- Meaningful filenames
- Duplicate prevention
- Progress feedback

## 📁 Project Structure
```
Ubuntu_Requests/
├── README.md
├── requirements.txt
├── ubuntu_image_fetcher.py
├── Fetched_Images/
│   └── (downloaded images will appear here)
└── tests/
    └── test_fetcher.py
```

## 🎯 Evaluation Checklist

- ✅ Uses requests library properly
- ✅ Handles network errors gracefully
- ✅ Creates directories appropriately
- ✅ Saves files in binary mode
- ✅ Extracts/generates filenames correctly
- ✅ Implements duplicate prevention
- ✅ Validates image content
- ✅ Uses respectful headers
- ✅ Clear, documented code
- ✅ Embodies Ubuntu principles

## 🚀 Advanced Features (Optional)

### Progress Bars
```python
from tqdm import tqdm
for chunk in response.iter_content(chunk_size=8192):
    # Update progress bar
```

### Image Metadata
```python
from PIL import Image
# Get image dimensions and format
```

### Configuration File
```python
import configparser
# Load settings from config.ini
```

## 🤝 Ubuntu Spirit in Practice

Remember, this isn't just about downloading images—it's about:
- Building tools that serve the community
- Respecting server resources and bandwidth
- Creating organized, shareable collections
- Handling failures with grace and understanding

## 📝 Sample README for Your Repo

```markdown
# Ubuntu Image Fetcher

*"I am because we are"* - A respectful image collection tool

## Philosophy
This tool embodies Ubuntu principles by connecting to the global web community respectfully and organizing resources for sharing.

## Features
- Graceful error handling
- Duplicate prevention
- Multiple URL support
- Cross-platform filename safety
- Progress tracking

## Usage
```bash
python ubuntu_image_fetcher.py
```

## Requirements
- Python 3.6+
- requests library

Install with: `pip install -r requirements.txt`
```

## 🎉 Completion Steps

1. **Code Implementation**: Complete the fetcher with all features
2. **Testing**: Verify with various URLs and error conditions  
3. **Documentation**: Write clear README and comments
4. **GitHub**: Push to Ubuntu_Requests repository
5. **Submission**: Submit repository URL

Remember: The goal isn't just working code, but code that embodies respect, community, and thoughtful design. Let Ubuntu guide your implementation!
