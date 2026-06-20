import cv2 as cv

# Cargar imagen
file = 'image.png'
img = cv.imread(file)

# IMAGEN EN ESCALA DE GRISES # 
gris = cv.cvtColor(img, cv.COLOR_BGR2GRAY)

# Info imagen
print("Info gris:", type(gris))
print("Heigh:t", gris.shape[0])
print("Weidth:", gris.shape[1])

# Pixel imagen
print("Pixel [0,0]:", gris[0,0])

# Pintar una lineas blancas en la imagen
i = 0
j = 0
while j <= 251:
    for i in range(252):
        gris[j,i] = 255
    j += 2

# IMAGEN ESCALA COLOR BGR #

# Info imagen
print("Info color:", type(img))
print("Heigh:t", img.shape[0])
print("Weidth:", img.shape[1])
print("Channels:", img.shape[2])

# Pixel imagen
print("Pixel [0,0]:", img[0,0])

# Pintar una lineas blancas en la imagen
i = 0
j = 0
while j <= 251:
    for i in range(252):
        img[j,i] = [255, 255, 255]
    j += 2

# Mostrar imagenes
cv.imshow('gris', gris)
#cv.imwrite("imagenGris.png", gris)
cv.imshow('color', img)
#cv.imwrite("imagenBGR.png", img)

cv.waitKey(0)
cv.destroyAllWindows() 