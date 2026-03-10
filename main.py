import cv2

def nada(x):
    pass

cap = cv2.VideoCapture(0)

cv2.namedWindow('Threshold')

cv2.createTrackbar('Limite', 'Threshold', 127, 255, nada)

print("Aplicação rodando! Pressione a tecla 'q' na janela do vídeo para fechar.")

while True:
    ret, frame = cap.read()
    if not ret:
        print("Erro ao ler a câmera.")
        break

    cinza = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    limite_atual = cv2.getTrackbarPos('Limite', 'Threshold')

    _, imagem_threshold = cv2.threshold(cinza, limite_atual, 255, cv2.THRESH_BINARY)

    cv2.imshow('1 - Original', frame)
    cv2.imshow('2 - Escala de Cinza', cinza)
    cv2.imshow('Threshold', imagem_threshold)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()