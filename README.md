# opencv-python
OpenCV es la librería de codigo abierto más grande del mundo para Visión Computacional.
Puedes desde manipular imagenes, aplicar filtros hasta usar algoritmos de detección y clasificación de objetos.
Puedes usarla en Python y cuenta con gran cantidad de documentación y tutoriales.

## Introducción openCV
En openCV una imagen esta representada por un arreglo de numpy, que contiene el tamaño de la imagen alto y ancho en pixeles, en el caso de una imagen es escala de grises solo tenemos un canal, lo que significa que cada pixel le corresponde un un valor entre 0 a 255.

```bash
Info gris: <class 'numpy.ndarray'>
Heigh:t 251
Weidth: 252
Pixel [0,0]: 71
```

Mientras que en una imagen a color tenemos aparte del tamaño el numero de canales que en este caso son 3 (BGR), en este caso a un pixel le corresponden 3 valores entre 0 a 255.

```bash
Info color: <class 'numpy.ndarray'>
Heigh:t 251
Weidth: 252
Channels: 3
Pixel [0,0]: [71 71 71]
```

Conociendo la información de un pixel podemos empezar a jugar con los pixeles y con todas las fuciones que tiene esta librería!

![imagenBGR](Introducción-opencv/image.png)
![imagenBGR](Introducción-opencv/imagenBGR.png)
![imageGris](Introducción-opencv/imagenGris.png)

## Referencias
https://opencv.org/
https://learnopencv.com/
https://opencv-tutorial.readthedocs.io/en/latest/index.html
https://www.youtube.com/@OMES-va
