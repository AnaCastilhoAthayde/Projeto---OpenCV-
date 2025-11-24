import cv2

# IP da câmera do celular
CAMERA_URL = "http://172.25.253.38:4747/video"

# Linha (posição vertical em % da tela)
LINE_POSITION = 0.5

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

cap = cv2.VideoCapture(CAMERA_URL)

if not cap.isOpened():
    print("Erro ao abrir a câmera")
    exit()

contador = 0
centros_anteriores = []

print("Iniciado! Pressione 'q' para sair.")

while True:
    ret, frame = cap.read()
    if not ret:
        continue

    altura, largura = frame.shape[:2]
    linha_y = int(altura * LINE_POSITION)

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    centros_atuais = []

    # Desenhar linha
    cv2.line(frame, (0, linha_y), (largura, linha_y), (0, 0, 255), 2)

    for (x, y, w, h) in faces:
        cx = x + w // 2
        cy = y + h // 2
        centros_atuais.append((cx, cy))

        # Desenhar rosto
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

    # Comparar posições anteriores com atuais
    for (cx, cy) in centros_atuais:
        for (px, py) in centros_anteriores:

            # Se cruzou a linha
            if (py < linha_y and cy >= linha_y) or (py > linha_y and cy <= linha_y):
                contador += 1
                # remove pra não contar várias vezes
                centros_anteriores.remove((px, py))
                break

    centros_anteriores = centros_atuais.copy()

    # Mostrar contador
    cv2.putText(frame, f"Contagem: {contador}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Contador Simples", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
