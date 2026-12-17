# from quote import get_quote
# from make_image import make_image

# q = get_quote()
# print("Quote:", q) 
# path = make_image(q["quote"], q["author"])
# print("Saved:", path)

from quote import get_quote
from make_image import make_image
from upload import upload_image
from post_instagram import post_image

q = get_quote()
print("Quote:", q)

path = make_image(q["quote"], q["author"])
print("Image saved:", path)

url = upload_image(path)
print("Hosted at:", url)

caption = f"“{q['quote']}”\n— {q['author']}\n\n#motivation #discipline #quotes #growth"
post_id = post_image(url, caption)
print("Posted! ID:", post_id)