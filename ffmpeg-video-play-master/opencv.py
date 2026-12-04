import cv2
import matplotlib.pyplot as plt
import numpy as np 
import logging

img = cv2.imread('lena.png')
assert img is not None, 'Failed to load lena.png'

 
# cv2.imshow('lena', img)
# cv2.waitKey(1000)

 
# logging.info("普通信息 info")
# logging.warning("普通信息 ware")
# logging.error("错误 error11")

# logging.error(img.shape)


# img = cv2.imread('lena.png', cv2.IMREAD_GRAYSCALE)
# cv2.imshow('lena', img)
# # cv2.waitKey(1000)
# cv2.imwrite('lena_gray.png', img)


# vc = cv2.VideoCapture('test.mp4')
# if vc.isOpened():
#     open , frame = vc.read()
#     print("视频打开成功")
# else:
#     open = False
#     print("视频打开失败")

# while open:
#     ret, frame = vc.read()
#     if frame is None:
#         break
#     if ret == True:
#        # gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
#         cv2.imshow('lena', frame)
#         if cv2.waitKey(10) & 0xFF == 27:
#             break
# vc.release()
# img = cv2.imread('11.png')
# b, g, r = cv2.split(img)
# cur_img = img
# # cur_img[:, :, 0] = 0
# # cv2.imshow('cur_img', cur_img)
# cur_img1 = img
 
# cur_img1[:, :, 0] = 0
# cv2.imshow('cur_img', cur_img1)
# # cv2.imshow('b', b)
# # cv2.imshow('g', g)
# # cv2.imshow('r', r)

# # img = cv2.merge((r,b,r))
# # cv2.imshow('img', img)
# cv2.waitKey(10000)


# cv2.destroyAllWindows()


# ---------- 边界填充（copyMakeBorder） ----------
# img = cv2.imread('lena.png')
# rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)   # 转成 matplotlib 期望的 RGB
# img = cv2.imread('lena.png')  # 重新读取，避免上面的通道修改影响原图
# top_size, bottom_size, left_size, right_size = (50, 50, 50, 50)



# replicate = cv2.copyMakeBorder(img, top_size, bottom_size, left_size, right_size, borderType=cv2.BORDER_REPLICATE)
# reflect = cv2.copyMakeBorder(img, top_size, bottom_size, left_size, right_size, cv2.BORDER_REFLECT)
# reflect101 = cv2.copyMakeBorder(img, top_size, bottom_size, left_size, right_size, cv2.BORDER_REFLECT_101)
# wrap = cv2.copyMakeBorder(img, top_size, bottom_size, left_size, right_size, cv2.BORDER_WRAP)
# constant = cv2.copyMakeBorder(img, top_size, bottom_size, left_size, right_size, cv2.BORDER_CONSTANT, value=0)

# plt.subplot(231), plt.imshow(img, 'gray'), plt.title('ORIGINAL')
# plt.subplot(232), plt.imshow(replicate, 'gray'), plt.title('REPLICATE')
# plt.subplot(233), plt.imshow(reflect, 'gray'), plt.title('REFLECT')
# plt.subplot(234), plt.imshow(reflect101, 'gray'), plt.title('REFLECT_101')
# plt.subplot(235), plt.imshow(wrap, 'gray'), plt.title('WRAP')
# plt.subplot(236), plt.imshow(constant, 'gray'), plt.title('CONSTANT')

# plt.subplot(231), plt.imshow(rgb), plt.title('ORIGINAL')


# plt.show()


# imglena = cv2.imread('lena.png')
# imgjing = cv2.imread('jing.png')


# # 关键：宽高与 imglena 保持一致
# imgjing = cv2.resize(imgjing, (imglena.shape[1], imglena.shape[0]))
# res = cv2.addWeighted(imglena, 0.5, imgjing, 1, 0)
# plt.imshow(cv2.cvtColor(res, cv2.COLOR_BGR2RGB))   # 避免红蓝互换

# plt.show()

# img = cv2.imread('lena.png')
# img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# ret, thresh1 = cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY)
# ret, thresh2 = cv2.threshold(img_gray, 127, 255, cv2.THRESH_BINARY_INV)
# ret, thresh3 = cv2.threshold(img_gray, 127, 255, cv2.THRESH_TRUNC)
# ret, thresh4 = cv2.threshold(img_gray, 127, 255, cv2.THRESH_TOZERO)
# ret, thresh5 = cv2.threshold(img_gray, 127, 255, cv2.THRESH_TOZERO_INV)

# titles = ['Original Image', 'BINARY', 'BINARY_INV', 'TRUNC', 'TOZERO', 'TOZERO_INV']
# images = [img_gray, thresh1, thresh2, thresh3, thresh4, thresh5]

# plt.figure(figsize=(10,6))
# for i in range(6):
#     plt.subplot(2, 3, i + 1)
#     plt.imshow(images[i], 'gray')
#     plt.title(titles[i])
#     plt.xticks([]), plt.yticks([])
# plt.tight_layout()
# plt.show()

# img = cv2.imread('lena.png')
# img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
# img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
# # 均值滤波 ，所有值加一起除以9
# blur = cv2.blur(img_gray, (5,5))
# # cv2.imshow('blur', blur)
# cv2.imshow('img', img)
# box = cv2.boxFilter(img, -1, (3, 3), normalize=False)
# cv2.imshow('box', box)
# cv2.waitKey(0)

# cv2.destroyAllWindows()





# ========== 1. 读取 dige.png，原图 + 5×5核腐蚀 ==========
# img = cv2.imread('lena.png')
# cv2.imshow('img', img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# kernel = np.ones((5,5), np.uint8)
# erosion = cv2.erode(img, kernel, iterations=1) # iterations：腐蚀迭代次数
# cv2.imshow('erosion', erosion)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# # ========== 2. 读取 pie.png，对比不同迭代次数腐蚀效果 ==========
# pie = cv2.imread('lena.png')
# cv2.imshow('pie', pie)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# kernel = np.ones((30,30), np.uint8)
# erosion_03 = cv2.erode(pie, kernel, iterations = 0)
# erosion_1 = cv2.erode(pie, kernel, iterations = 1)
# erosion_2 = cv2.erode(pie, kernel, iterations = 2)
# erosion_3 = cv2.erode(pie, kernel, iterations = 3)
# res = np.hstack((erosion_03, erosion_1, erosion_2, erosion_3)) # 横向拼接三张图
# cv2.imshow('res', res)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# ========== 第一组：dige.png 原图 + 3×3核腐蚀 ==========
# img = cv2.imread('lena.png')
# cv2.imshow('img', img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# # 先腐蚀
# kernel = np.ones((3,3), np.uint8)
# dige_erosion = cv2.erode(img, kernel, iterations = 1)
# cv2.imshow('erosion', dige_erosion)  # 这里你原代码有bug：变量名写错了，写的是 erosion，应该是 dige_erosion
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# # 再膨胀（用腐蚀后的图去膨胀）
# kernel = np.ones((3,3), np.uint8)
# dige_dilate = cv2.dilate(dige_erosion, kernel, iterations = 1)
# cv2.imshow('dilate', dige_dilate)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# pie = cv2.imread('lena.png')
# kernel = np.ones((30,30), np.uint8)
# dilate_1 = cv2.dilate(pie, kernel, iterations = 1)
# dilate_2 = cv2.dilate(pie, kernel, iterations = 2)
# dilate_3 = cv2.dilate(pie, kernel, iterations = 3)
# res = np.hstack((img, dilate_1, dilate_2, dilate_3))
# cv2.imshow('res', res)
# cv2.waitKey(0)
# cv2.destroyAllWindows()





# 读取图片
# pie = cv2.imread('jing.png')
# # 构造7×7全1结构元（卷积核）
# kernel = np.ones((7, 7), np.uint8)

# # 膨胀：白色区域向外扩张，iterations=5 膨胀5次
# dilate = cv2.dilate(pie, kernel, iterations = 5)
# # 腐蚀：白色区域向内收缩，iterations=5 腐蚀5次
# erosion = cv2.erode(pie, kernel, iterations = 5)

# # ✅ 形态学梯度 = 膨胀 - 腐蚀（边缘提取）
# gradient = cv2.subtract(dilate, erosion)

# # 横向拼接：膨胀图 | 腐蚀图 | 梯度结果图
# res = np.hstack((dilate, erosion, gradient))

# cv2.imshow('res', res)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


# pie = cv2.imread("lena.png", 0)  # 0 代表灰度图
# # 定义结构核
# kernel = np.ones((3,3), np.uint8)

# # 形态学梯度  梯度 = 膨胀图 − 腐蚀图
 
# gradient = cv2.morphologyEx(pie, cv2.MORPH_GRADIENT, kernel)

# cv2.imshow('original', pie)
# cv2.imshow('gradient', gradient)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# # 构造核（原图代码缺失这一行，必须加上！）
# kernel = np.ones((1,5), np.uint8)

# # ---------------- 礼帽 / 顶帽 MORPH_TOPHAT ----------------
# img = cv2.imread('lena.png')
# # 礼帽 = 原图 - 开运算(先腐蚀，再膨胀)
# tophat = cv2.morphologyEx(img, cv2.MORPH_TOPHAT, kernel)
# cv2.imshow('tophat', tophat)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# # ---------------- 黑帽 MORPH_BLACKHAT ----------------
# img = cv2.imread('lena.png')
# # 黑帽 = 闭运算(先膨胀，再腐蚀) - 原图
# blackhat = cv2.morphologyEx(img, cv2.MORPH_BLACKHAT, kernel)
# cv2.imshow('blackhat', blackhat)
# cv2.waitKey(0)
# cv2.destroyAllWindows()


#傅里叶变换概述  满足条件的时域信号，都可以拆解成无数不同频率、幅度、相位的正弦 / 余弦波的叠加
# 傅里叶变换就是完成「时域 ↔ 频域」互相转换的数学工具。
# 时域：信号随时间变化（我们直观看到的波形）
# 频域：信号由哪些频率分量组成（频谱图）

# 创建MOG2背景分离器
bg_sub = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=16, detectShadows=True)

cap = cv2.VideoCapture("test.mp4")
if not cap.isOpened():
    raise RuntimeError('Failed to open test.mp4')
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break
    # 得到前景掩码
    fg_mask = bg_sub.apply(frame)
    
    cv2.imshow("frame", frame)
    cv2.imshow("mog2 mask", fg_mask)
    if cv2.waitKey(30) & 0xff == 27:
        break
cap.release()
cv2.destroyAllWindows()










