def count_bright_spots(pixels):
    num_bright_spots = 0
    for i in range(1, len(pixels) - 1):
        if pixels[i + 1] < pixels[i] and pixels[i - 1] < pixels[i]:
            num_bright_spots += 1
    return num_bright_spots

