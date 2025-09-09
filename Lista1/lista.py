import cv2
import numpy as np
import math
import matplotlib.pyplot as plt

lena = cv2.imread('lena.png')
img_aluno = cv2.imread('img_aluno.png')

def cinza(img):
    img_cinza = img.astype(np.float16)
    c = ((img_cinza[:,:,0] + img_cinza[:,:,1] + img_cinza[:,:,2])/3)
    c = c.astype(np.uint8)
    cv2.imshow('Imagem cinza', c)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def negativo(img):
    img_negativo = 255 - img
    cv2.imshow('Imagem negativo', img_negativo)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def normalizacao(img, c, d):
    img_normal = cv2.normalize(img, None, alpha=c, beta=d, norm_type=cv2.NORM_MINMAX, dtype=cv2.CV_8U)
    cv2.imshow('Imagem normalizada', img_normal)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def op_log(img):
    img = img.astype(np.float32)
    c = 255 / np.log1p(np.max(img))
    img_log = c * np.log1p(img)
    img_log = np.clip(img_log, 0, 255)
    img_log = img_log.astype(np.uint8)
    cv2.imshow('Imagem logaritmizada', img_log)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def op_pot(img, c, y):
    img = img.astype(np.float32) / 255
    img_pot = c * (img ** y)
    img_pot = np.clip(img_pot * 255, 0, 255)
    img_pot = img_pot.astype(np.uint8)
    cv2.imshow('Imagem potencializada', img_pot)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

def fatiamento_bits(img):
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    planos = []
    for i in range(8): 
        plano = (img_gray >> i) & 1 
        plano = (plano * 255).astype(np.uint8) 
        planos.append(plano)
        cv2.imshow(f'Plano de bit {i}', plano)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return planos

def histograma(img):
    hist, bins = np.histogram(img.flatten(), 256, [0,256])
    return hist

def histograma_normalizado(img):
    hist = histograma(img)
    return hist / hist.sum()

def histograma_acumulado(img):
    hist = histograma(img)
    return np.cumsum(hist)

def histograma_acumulado_normalizado(img):
    hist = histograma_normalizado(img)
    return np.cumsum(hist)

def plot_hist(hist, title="Histograma"):
    plt.figure()
    plt.title(title)
    plt.plot(hist)
    plt.xlim([0,256])
    plt.show()

def equalizacao_histograma(img):
    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    eq = cv2.equalizeHist(img_gray)
    cv2.imshow("Original (cinza)", img_gray)
    cv2.imshow("Equalizada", eq)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    return eq

# chamando filtro negativo
negativo(lena)
negativo(img_aluno)

# normalizando imagens
normalizacao(lena, 0, 100)
normalizacao(img_aluno, 0, 100)

# operador logaritmico
op_log(lena)
op_log(img_aluno)

# operador de potencia
op_pot(lena, 1, 2)
op_pot(img_aluno, 1, 2)

# fatiamento de bits
fatiamento_bits(lena)
fatiamento_bits(img_aluno)

# convertendo a imagem unequalized.jpg para níveis de cinza e gerando histograma
unequalized = cv2.imread("unequalized.jpg")
unequalized_gray = cv2.cvtColor(unequalized, cv2.COLOR_BGR2GRAY)
plot_hist(histograma(unequalized_gray), "Histograma - unequalized (cinza)")

# gerando 3 histogramas para cada camada r g b
cores = ("b","g","r")
for i,col in enumerate(cores):
    hist = histograma(img_aluno[:,:,i])
    plt.plot(hist, color=col)
plt.title("Histogramas RGB - img_aluno")
plt.show()

# convertendo img_aluno para níveis de cinza e gerando histogramas a b c d
img_aluno_gray = cv2.cvtColor(img_aluno, cv2.COLOR_BGR2GRAY)
plot_hist(histograma(img_aluno_gray), "A. Histograma")
plot_hist(histograma_normalizado(img_aluno_gray), "B. Histograma normalizado")
plot_hist(histograma_acumulado(img_aluno_gray), "C. Histograma acumulado")
plot_hist(histograma_acumulado_normalizado(img_aluno_gray), "D. Histograma acumulado normalizado")

# chamando a equalizacao do histograma
equalizacao_histograma(lena)
equalizacao_histograma(unequalized)
equalizacao_histograma(img_aluno)





