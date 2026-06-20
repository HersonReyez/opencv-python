# Codigo generado por Gemini #
# version de python 3.11.9 #
# Paquetes utilizados en requeriments.txt#

import cv2 as cv
import mediapipe as mp
import numpy as np

# Inicializar MediaPipe para la detección de manos
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=2, 
    min_detection_confidence=0.7, 
    min_tracking_confidence=0.7
)

# Configuración del arte ASCII
# Paleta de 70 caracteres ordenados por densidad visual
ascii_chars = "$@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\|()1{}[]?-_+~<>i!lI;:,\"^`'. "
# Reduce el paso de 10 a 5 o 6 para tener muchos más caracteres en pantalla
paso = 6 # Tamaño del bloque/pixel ASCII en el video (en píxeles)

cap = cv.VideoCapture(0)

while True:
    ret, frame = cap.read()
    if not ret:
        break
        
    frame = cv.flip(frame, 1)
    rgb_frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    resultados = hands.process(rgb_frame)
    
    alto, ancho, _ = frame.shape
    
    # Solo procedemos si detecta EXACTAMENTE 2 manos para poder dibujar "entre" ellas
    if resultados.multi_hand_landmarks and len(resultados.multi_hand_landmarks) == 2:
        
        # Separar las dos manos detectadas
        mano_1 = resultados.multi_hand_landmarks[0]
        mano_2 = resultados.multi_hand_landmarks[1]
        
        # Extraer todas las coordenadas X e Y (en píxeles) para ambas manos
        m1_x = [int(p.x * ancho) for p in mano_1.landmark]
        m1_y = [int(p.y * alto) for p in mano_1.landmark]
        
        m2_x = [int(p.x * ancho) for p in mano_2.landmark]
        m2_y = [int(p.y * alto) for p in mano_2.landmark]
        
        # Determinar cuál mano está a la izquierda y cuál a la derecha
        # Comparamos el mínimo X de cada mano
        if min(m1_x) < min(m2_x):
            # La mano 1 es la izquierda
            limite_izquierdo = max(m1_x) # Parte más a la derecha de la mano izquierda
            limite_derecho = min(m2_x)   # Parte más a la izquierda de la mano derecha
        else:
            # La mano 2 es la izquierda
            limite_izquierdo = max(m2_x)
            limite_derecho = min(m1_x)
            
        # Para la altura (Y), tomamos el punto más alto y más bajo general de ambas manos
        y_min = min(min(m1_y), min(m2_y))
        y_max = max(max(m1_y), max(m2_y))
        
        margen = 10
        x_min = max(0, limite_izquierdo + margen)
        x_max = min(ancho, limite_derecho - margen)
        y_min = max(0, y_min)
        y_max = min(alto, y_max)
        
        # 1. VALIDAR Y EXTRAER LA MATRIZ (ROI)
        # Aseguramos que las manos no se hayan cruzado (x_max > x_min)
        if x_max > x_min and y_max > y_min:
            
            # Dibujar el marco delimitador
            cv.rectangle(frame, (x_min, y_min), (x_max, y_max), (255, 255, 255), 1)
            
            roi = frame[y_min:y_max, x_min:x_max]
            roi_gris = cv.cvtColor(roi, cv.COLOR_BGR2GRAY)
            
            # 2. CREAR EL LIENZO PARA EL ARTE ASCII
            # Creamos una imagen negra del mismo tamaño que el ROI
            roi_ascii = np.zeros_like(roi)
            
            # 3. CONVERTIR PIXELES A ASCII EN PANTALLA
            # Recorremos la matriz en saltos dictados por la variable 'paso'
            for y in range(0, roi_gris.shape[0], paso):
                for x in range(0, roi_gris.shape[1], paso):
                    
                    # Extraer el pequeño bloque 10x10
                    bloque = roi_gris[y:y+paso, x:x+paso]
                    
                    if bloque.size == 0:
                        continue
                        
                    # Calcular el brillo promedio de ese bloque
                    brillo = np.mean(bloque)
                    
                    # Mapear el brillo al índice de caracteres ASCII (0 a len-1)
                    indice = int((brillo / 255.0) * (len(ascii_chars) - 1))
                    caracter = ascii_chars[indice]
                    
                    # Dibujar el carácter en nuestro lienzo negro.
                    # El color es verde estilo terminal hacker (0, 255, 0)
                    cv.putText(
                        roi_ascii, 
                        caracter, 
                        (x, y + paso - 2), 
                        cv.FONT_HERSHEY_SIMPLEX, 
                        0.25, # Escala de fuente adaptada al paso de 10px
                        (0, 255, 0), 
                        1
                    )
            
            # 4. REEMPLAZAR LA REGIÓN ORIGINAL CON EL LIENZO ASCII
            frame[y_min:y_max, x_min:x_max] = roi_ascii

    # Mostrar el resultado final
    cv.imshow('Video ASCII interactivo', frame)
    
    if cv.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv.destroyAllWindows()