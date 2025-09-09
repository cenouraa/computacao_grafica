import cv2
import numpy as np
import matplotlib.pyplot as plt
import math

def image_convolution(f, w, debug=False):
    N,M = f.shape
    n,m = w.shape
    
    a = int((n-1)/2)
    b = int((m-1)/2)

    # obtem filtro invertido
    w_flip = np.flip( np.flip(w, 0) , 1)

    g = np.zeros(f.shape, dtype=np.uint8)

    # para cada pixel:
    for x in range(a,N-a):
        for y in range(b,M-b):
            # obtem submatriz a ser usada na convolucao
            sub_f = f[ x-a : x+a+1 , y-b:y+b+1 ]
            if (debug==True):
                print(str(x)+","+str(y)+" - subimage:\n"+str(sub_f))
            # calcula g em x,y
            g[x,y] = np.sum( np.multiply(sub_f, w_flip)).astype(np.uint8)

    return g

lena = cv2.imread('lena.png')
img_aluno = cv2.imread('img_aluno.png')
lena_pb = cv2.cvtColor(lena, cv2.COLOR_BGR2GRAY)
img_aluno_pb = cv2.cvtColor(img_aluno, cv2.COLOR_BGR2GRAY)

# smoothing (ex1)
w_med = np.matrix([[1, 1, 1], [1, 1, 1], [1, 1, 1]])/9.0
print(w_med)

lena_media = image_convolution(lena_pb, w_med)
img_aluno_media = image_convolution(img_aluno_pb, w_med)

# plt.figure(figsize=(12,12)) 
# plt.subplot(121)
# plt.imshow(cv2.cvtColor(lena_pb, cv2.COLOR_BGR2RGB), cmap="gray", vmin=0, vmax=255)
# plt.title("imagem original, ruidosa")
# plt.axis('off')
# plt.subplot(122)
# plt.imshow(cv2.cvtColor(lena_media, cv2.COLOR_BGR2RGB), cmap="gray", vmin=0, vmax=255)
# plt.title("imagem convoluída com filtro de media")
# plt.axis('off')
# plt.show()

# plt.figure(figsize=(12,12)) 
# plt.subplot(121)
# plt.imshow(cv2.cvtColor(img_aluno_pb, cv2.COLOR_BGR2RGB), cmap="gray", vmin=0, vmax=255)
# plt.title("imagem original, ruidosa")
# plt.axis('off')
# plt.subplot(122)
# plt.imshow(cv2.cvtColor(img_aluno_media, cv2.COLOR_BGR2RGB), cmap="gray", vmin=0, vmax=255)
# plt.title("imagem convoluída com filtro de media")
# plt.axis('off')
# plt.show()

# #diferencial (ex2)
# w_diff = np.matrix([[ 0, -1,  0], 
#                     [-1,  4, -1], 
#                     [ 0, -1,  0]])
# print(w_diff)
# lena_diff = image_convolution(lena_pb, w_diff)
# img_aluno_diff = image_convolution(img_aluno_pb, w_diff)

# plt.figure(figsize=(12,12)) 
# plt.subplot(121)
# plt.imshow(cv2.cvtColor(lena_pb, cv2.COLOR_BGR2RGB), cmap="gray", vmin=0, vmax=255)
# plt.title("original image")
# plt.axis('off')
# plt.subplot(122)
# plt.imshow(cv2.cvtColor(lena_diff, cv2.COLOR_BGR2RGB), cmap="gray", vmin=0, vmax=255)
# plt.title("image filtered with differential filter")
# plt.axis('off')
# plt.show()

# plt.figure(figsize=(12,12)) 
# plt.subplot(121)
# plt.imshow(cv2.cvtColor(img_aluno_pb, cv2.COLOR_BGR2RGB), cmap="gray", vmin=0, vmax=255)
# plt.title("original image")
# plt.axis('off')
# plt.subplot(122)
# plt.imshow(cv2.cvtColor(img_aluno_diff, cv2.COLOR_BGR2RGB), cmap="gray", vmin=0, vmax=255)
# plt.title("image filtered with differential filter")
# plt.axis('off')
# plt.show()

# #diferencial (ex3)
# w_vert = np.matrix([[-1, 0, 1], 
#                     [-1, 0, 1], 
#                     [-1, 0, 1]])
# print(w_vert)

# lena_vert = image_convolution(lena_pb, w_vert)

# # exibindo imagem 1 e filtrada por w_diff
# plt.figure(figsize=(12,12)) 
# plt.subplot(121)
# plt.imshow(lena_pb, cmap="gray", vmin=0, vmax=255)
# plt.title("imagem 1")
# plt.axis('off')
# plt.subplot(122)
# plt.imshow(lena_vert, cmap="gray", vmin=0, vmax=255)
# plt.title("imagem 1 convoluída com filtro diferencial vertical")
# plt.axis('off')
# plt.show()

# img_aluno_vert = image_convolution(img_aluno_pb, w_vert)
# plt.figure(figsize=(12,12)) 
# plt.subplot(121)
# plt.imshow(img_aluno_pb, cmap="gray", vmin=0, vmax=255)
# plt.title("imagem 1")
# plt.axis('off')
# plt.subplot(122)
# plt.imshow(img_aluno_vert, cmap="gray", vmin=0, vmax=255)
# plt.title("imagem 1 convoluída com filtro diferencial vertical")
# plt.axis('off')
# plt.show()

# #laplaciano (ex4)
# lena_laplacian = cv2.Laplacian(lena_pb,cv2.CV_64F)
# img_aluno_laplacian = cv2.Laplacian(img_aluno_pb,cv2.CV_64F)

# plt.figure(figsize=(12,12)) 
# plt.subplot(131)
# plt.imshow(lena_pb, cmap="gray", vmin=0, vmax=255)
# plt.title("Original")
# plt.subplot(132)
# plt.imshow(lena_laplacian, cmap="gray", vmin=0, vmax=255)
# plt.title("Laplace")
# plt.axis('off')
# plt.show()

# plt.figure(figsize=(12,12)) 
# plt.subplot(131)
# plt.imshow(img_aluno_pb, cmap="gray", vmin=0, vmax=255)
# plt.title("Original")
# plt.subplot(132)
# plt.imshow(img_aluno_laplacian, cmap="gray", vmin=0, vmax=255)
# plt.title("Laplace")
# plt.axis('off')
# plt.show()

# #sobel (ex7)
# lenax = cv2.Sobel(lena_pb,cv2.CV_8U,1,0,ksize=5)
# lenay = cv2.Sobel(lena_pb,cv2.CV_8U,0,1,ksize=5)
# sobel = lenax + lenay

# plt.figure(figsize=(12,12)) 
# plt.subplot(122)
# plt.imshow(sobel, cmap="gray", vmin=0, vmax=255)
# plt.title("Sobel")
# plt.axis('off')
# plt.subplot(121)
# plt.imshow(lena_pb, cmap="gray", vmin=0, vmax=255)
# plt.title("Original")
# plt.show()

# img_alunox = cv2.Sobel(img_aluno_pb,cv2.CV_8U,1,0,ksize=5)
# img_alunoy = cv2.Sobel(img_aluno_pb,cv2.CV_8U,0,1,ksize=5)
# sobel = img_alunox + img_alunoy

# plt.figure(figsize=(12,12)) 
# plt.subplot(122)
# plt.imshow(sobel, cmap="gray", vmin=0, vmax=255)
# plt.title("Sobel")
# plt.axis('off')
# plt.subplot(121)
# plt.imshow(img_aluno_pb, cmap="gray", vmin=0, vmax=255)
# plt.title("Original")
# plt.show()

# #prewitt (ex6)
# kernelx = np.array([[1,1,1],[0,0,0],[-1,-1,-1]])
# kernely = np.array([[-1,0,1],[-1,0,1],[-1,0,1]])
# lena_prewittx = cv2.filter2D(lena_pb, -1, kernelx)
# lena_prewitty = cv2.filter2D(lena_pb, -1, kernely)
# lena_prewitt = lena_prewittx + lena_prewitty

# plt.figure(figsize=(12,12)) 
# plt.subplot(121)
# plt.imshow(lena_pb, cmap="gray", vmin=0, vmax=255)
# plt.title("Original")
# plt.axis('off')
# plt.subplot(122)
# plt.imshow(lena_prewitt, cmap="gray", vmin=0, vmax=255)
# plt.title("Prewitt")
# plt.show()

# img_aluno_prewittx = cv2.filter2D(img_aluno_pb, -1, kernelx)
# img_aluno_prewitty = cv2.filter2D(img_aluno_pb, -1, kernely)
# img_aluno_prewitt = img_aluno_prewittx + img_aluno_prewitty

# plt.figure(figsize=(12,12)) 
# plt.subplot(121)
# plt.imshow(img_aluno_pb, cmap="gray", vmin=0, vmax=255)
# plt.title("Original")
# plt.axis('off')
# plt.subplot(122)
# plt.imshow(img_aluno_prewitt, cmap="gray", vmin=0, vmax=255)
# plt.title("Prewitt")
# plt.show()

def roberts_edge_detection(img_gray):
    kernelx = np.array([[1, 0],
                        [0, -1]], dtype=np.float32)
    kernely = np.array([[0, 1],
                        [-1, 0]], dtype=np.float32)

    gx = cv2.filter2D(img_gray, -1, kernelx)
    gy = cv2.filter2D(img_gray, -1, kernely)
    grad = np.sqrt(np.square(gx.astype(np.float32)) + np.square(gy.astype(np.float32)))
    grad = np.clip(grad, 0, 255).astype(np.uint8)

    return grad

lena_roberts = roberts_edge_detection(lena_pb)
img_aluno_roberts = roberts_edge_detection(img_aluno_pb)
plt.figure(figsize=(12,12)) 
plt.subplot(121)
plt.imshow(lena_pb, cmap="gray")
plt.title("Imagem Original")
plt.axis('off')
plt.subplot(122)
plt.imshow(lena_roberts, cmap="gray")
plt.title("Detector de Roberts")
plt.axis('off')
plt.show()

plt.figure(figsize=(12,12)) 
plt.subplot(121)
plt.imshow(img_aluno_pb, cmap="gray")
plt.title("Imagem Original")
plt.axis('off')
plt.subplot(122)
plt.imshow(img_aluno_roberts, cmap="gray")
plt.title("Detector de Roberts")
plt.axis('off')
plt.show()

