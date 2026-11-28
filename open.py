import rasterio

import matplotlib.pyplot as plt
import numpy as np
#=====================读取图像=====================
# tci_path = r"D:\pypractice\S2C_MSIL2A_20260417T032531_N0512_R018_T49SCT_20260417T062613.SAFE\GRANULE\L2A_T49SCT_A008425_20260417T033634\IMG_DATA\R10m\T49SCT_20260417T032531_TCI_10m.jp2"
# with rasterio.open(tci_path) as src:
#     print("宽度：",src.width)
#     print("高度：",src.height)
#     #RGB三波段
#     red = src.read(1)
#     green = src.read(2)
#     blue = src.read(3)
# #=================堆叠图像====================
# rgb = np.stack([red,green,blue],axis = 2)
# plt.imshow(rgb)
# plt.show()
# print("程序结束")

