from PIL import Image
import os


for file in os.listdir('orig'):
	if file.endswith('png'):
		image_file = Image.open(os.path.join('orig', file)) #path is important
		image_file = image_file.convert('L')
		#image_file.save('results/' + file[:-4] + '_grey.png')
		image_file.save(os.path.join('results', file[:-4] + '_grey.png'))