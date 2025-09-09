def cinza(img):
    img_cinza = img.astype(np.float16)
    c = ((img_cinza[:,:,0] + img_cinza[:,:,1] + img_cinza[:,:,2])/3)
    c = c.astype(np.uint8)
    cv2.imshow('Imagem cinza', c)
    cv2.waitKey(0)
    cv2.destroyAllWindows()