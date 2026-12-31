import cv2

# Read the input image
img = cv2.imread(r"C:\Users\YOGITHA\Desktop\Hazy-Mountain-Valley.jpg")

if img is None:
    print("Image not found. Check the file path.")
else:
    # Calculate histogram for each color
    colors = ('b', 'g', 'r')

    for i, color in enumerate(colors):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])

        # Display histogram
        import matplotlib.pyplot as plt
        plt.plot(hist, color=color)

    plt.title("Color Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")
    plt.show()
