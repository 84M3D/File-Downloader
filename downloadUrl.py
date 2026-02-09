import requests
import os

DOWNLOAD_DIR = "downloads/"
if not os.path.exists("downloads"):
    os.makedirs("downloads")

def download(url,limit):
    response = requests.get(url,stream=True)
    response.raise_for_status()
    size = int(response.headers.get('content-length'))

    print(size)

    if size > limit :
        raise Exception("out of limit")
    
    file_name = url.split("/")[-1]
    file_path = DOWNLOAD_DIR + file_name
    
    with open(file_path,"wb") as file :
        print("start downloading ...")
        for chunk in response.iter_content(chunk_size=100):
            file.write(chunk)

    return file_path
