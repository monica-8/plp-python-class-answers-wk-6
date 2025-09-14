import os
import requests
from urllib.parse import urlparse

def download_image():
    # Prompt the user for a URL
    url = input('Enter the URL of the image to download: ')

    # Create directory if it doesn't exist
    directory = 'Fetched_Images'
    os.makedirs(directory, exist_ok=True)

    try:
        # Fetch the image with requests
        response = requests.get(url)
        response.raise_for_status()  # Check for HTTP errors

        # Extract filename from URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # Generate a default filename if not found
        if not filename or '.' not in filename:
            filename = 'downloaded_image.jpg'

        # Full path to save the image
        filepath = os.path.join(directory, filename)

        # Save the image in binary mode
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f'Image saved as {filepath}')

    except requests.exceptions.RequestException as e:
        print(f'An error occurred: {e}')

# To use the script, call download_image()
