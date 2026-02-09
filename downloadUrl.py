import requests
from urllib.parse import urlparse
import os

DOWNLOAD_DIR = "downloads/"
if not os.path.exists("downloads"):
    os.makedirs("downloads")

headers = {
    "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/144.0.0.0 Safari/537.36"
}

def download(url,limit):
    response = requests.get(url,stream=True,headers=headers)
    response.raise_for_status()
    size = int(response.headers.get('content-length'))

    if size > limit :
        raise Exception("out of limit")
    
    parse = urlparse(url)
    file_name = os.path.basename(parse.path)
    file_path = DOWNLOAD_DIR + file_name
    
    with open(file_path,"wb") as file :
        for chunk in response.iter_content(chunk_size=100):
            file.write(chunk)

    return file_path
