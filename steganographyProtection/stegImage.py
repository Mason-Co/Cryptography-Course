# This detects hidden images
#You can change the name of the file “encoded.tif”
#Open the file decoded.tif to see if there is another image
from PIL import Image
MAX_COLOR_VALUE = 256
MAX_BIT_VALUE = 8

def make_image(data, resolution):
    image = Image.new("RGB", resolution)
    image.putdata(data)
    return image
def get_n_least_significant_bits(value, n):
    value = value << MAX_BIT_VALUE - n
    value = value % MAX_COLOR_VALUE
    return value >> MAX_BIT_VALUE - n

def shift_n_bits_to_8(value, n):
    return value << MAX_BIT_VALUE - n

def decode(image_to_decode, n_bits):
    width, height = image_to_decode.size
    encoded_image = image_to_decode.load()

    data = []

    for y in range(height):
        for x in range(width):
            r_encoded, g_encoded, b_encoded = encoded_image[x, y]

            r_encoded = get_n_least_significant_bits(r_encoded, n_bits)
            g_encoded = get_n_least_significant_bits(g_encoded, n_bits)
            b_encoded = get_n_least_significant_bits(b_encoded, n_bits)

            r_encoded = shift_n_bits_to_8(r_encoded, n_bits)
            g_encoded = shift_n_bits_to_8(g_encoded, n_bits)
            b_encoded = shift_n_bits_to_8(b_encoded, n_bits)

            data.append((r_encoded, g_encoded, b_encoded))
    return make_image(data, image_to_decode.size)

#mainline
print('This detects hidden images.  \nMake sure you do not send a hidden image to someone else.')
encoded_image_path = "encoded.tif"
decoded_image_path = "decoded.tif"
n_bits = 2

image_to_decode = Image.open(encoded_image_path)
decode(image_to_decode, n_bits).save(decoded_image_path)