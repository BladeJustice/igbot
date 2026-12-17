from dotenv import load_dotenv
load_dotenv()  # reads .env BEFORE cloudinary loads its settings

import cloudinary.uploader

def upload_image(path):
    result = cloudinary.uploader.upload(path, folder="quote-bot")
    return result["secure_url"]   # the public https:// link

if __name__ == "__main__":
    print(upload_image("post.jpg"))
