from PIL import Image
for fn in sorted(['input_file_0.png', 'input_file_1.png', 'input_file_2.png', 'input_file_3.png']):
    im = Image.open(fn)
    print(fn, im.size, im.mode)