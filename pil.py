from PIL import Image
image_file = Image.open('color.png')
image_file = image_file.convert('L')
image_file.save('bnw.png')