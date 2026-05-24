from PIL import Image
from PIL import ImageDraw
from PIL import ImageFont

text = input("Enter some text: ")
img = Image.open('cat.png')
draw = ImageDraw.Draw(img)
font_Image = ImageFont.truetype("Roboto-Black.ttf",100)

image_width, image_height = img.size
text_width, text_height = draw.textsize(text)

draw.text((image_width/2, image_height/2), text,(255,0,0), font=font_Image, anchor="mm")

img.save("sample_out_img.png")
