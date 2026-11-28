# 功能：读取哨兵影像，计算NDVI和NDWI，并保存结果图
# 数据：Sentinel - 2 遥感影像，为武汉地区
# 方法：用rasterio读取遥感影像波段，计算NDVI与NDWI，使用matplotlib可视化并保存结果

import os
import rasterio
import numpy as np
import matplotlib.pyplot as plt

#=============工具函数==============
def read_band(filepath):
    with rasterio.open(filepath) as src:
        return src.read(1).astype(float)#读取单波段，返回浮点数组

def calc_ndvi(nir,red):
    return (nir - red ) / ( nir + red + 1e-10)#加极小值防止分母为0

def calc_ndwi(nir,green):
    return (green - nir ) / ( green + nir + 1e-10)

def debug_info(ndvi,ndwi):#调试信息，根据实际范围手动设置最值
    print("NDVI 最小值：", ndvi.min(), "NDVI 最大值：", ndvi.max())
    print("NDWI 最小值：", ndwi.min(), "NDWI 最大值：", ndwi.max())

def save_image(data,title,cmap,vmin,vmax,path):
    plt.figure(figsize = (10,8))#图像窗口
    plt.imshow(data,cmap = cmap,vmin = vmin,vmax = vmax)#显示图像
    plt.colorbar(label = title)#色彩渐变条
    plt.axis('on')#显示坐标轴
    plt.savefig(path, dpi=150, bbox_inches='tight')#保存图像
    plt.show()
    plt.close()

def main():
    os.makedirs("output",exist_ok = True)#创建输出文件夹output，若已存在则不报错，直接使用即可

    red_path = "D:\pypractice\S2B_MSIL2A_20260314T025539_N0512_R032_T50RKU_20260314T074442.SAFE\GRANULE\L2A_T50RKU_A047105_20260314T030221\IMG_DATA\R10m\T50RKU_20260314T025539_B04_10m.jp2"
    green_path = "D:\pypractice\S2B_MSIL2A_20260314T025539_N0512_R032_T50RKU_20260314T074442.SAFE\GRANULE\L2A_T50RKU_A047105_20260314T030221\IMG_DATA\R10m\T50RKU_20260314T025539_B03_10m.jp2"
    nir_path = "D:\pypractice\S2B_MSIL2A_20260314T025539_N0512_R032_T50RKU_20260314T074442.SAFE\GRANULE\L2A_T50RKU_A047105_20260314T030221\IMG_DATA\R10m\T50RKU_20260314T025539_B08_10m.jp2"

    red = read_band(red_path)
    green = read_band(green_path)
    nir = read_band(nir_path)

    ndvi = calc_ndvi(nir, red)
    ndwi = calc_ndwi(nir,green)

    if True:#开发调试阶段为True,目的是查看数据范围是否合理，若在正式运行阶段可改为False，则为静默运行（不输出信息）
        debug_info(ndvi,ndwi)

    save_image(ndvi,"NDVI", "RdYlGn", -0.7, 0.8, "output/ndvi.png")
    save_image(ndwi,"NDWI","Blues",  -1.0,0.7,"output/ndwi.png")

    print("完成，图片已保存")

if __name__ == "__main__":#如果（我这个文件是作为主角被直接运行的）那就执行主程序；否则是被当作配角（工具包）导入的什么都不做，安静等待被调用
        main()


# #===============NDWI================
# #===============绿波段===============
# with rasterio.open("D:\pypractice\S2B_MSIL2A_20260314T025539_N0512_R032_T50RKU_20260314T074442.SAFE\GRANULE\L2A_T50RKU_A047105_20260314T030221\IMG_DATA\R10m\T50RKU_20260314T025539_B03_10m.jp2") as src:
#     green = src.read(1).astype(float)
# #===============近红外波段===============
# with rasterio.open("D:\pypractice\S2B_MSIL2A_20260314T025539_N0512_R032_T50RKU_20260314T074442.SAFE\GRANULE\L2A_T50RKU_A047105_20260314T030221\IMG_DATA\R10m\T50RKU_20260314T025539_B08_10m.jp2") as src:
#     nir = src.read(1).astype(float)
# #============计算NDWI=================
# ndwi = (green - nir ) / ( green + nir + 1e-10)
# #=============显示NDWI图像============
# plt.figure(figsize = (10,8))#图像窗口
# #百分比拉伸，让图案对比度更强,但是本次图像效果很差，会让市区也显示为红色
# #vmin = np.percentile(ndwi,5)#2-5%之间的值为最暗色
# #vmax = np.percentile(ndwi,95)#95-98%之间的值为最亮色
# image = plt.imshow(ndwi , cmap = 'RdYlGn',vmin = -1.0, vmax = 0.7 )#以红黄绿渐变为主的图像
# plt.colorbar(image, label = 'NDWI Value')#色彩渐变条
# plt.title('NDWI')
# plt.axis('on')
# #========显示最大最小值，目的是根据这个手动调整最值==========
# # print("NDWI 最小值：",ndwi.min())
# # print("NDWI 最大值：",ndwi.max())
# #==========统计ndwi < 0像元占比==========================
# # negative_ratio = (ndwi < 0).sum() / ndwi.size * 100
# # print(f"NDWI < 0 的像元占比：{negative_ratio:.2f}%")
# plt.savefig('ndwi.png',dpi = 150,bbox_inches = 'tight')#设置分辨率与保存区域（分辨率为150；自动裁剪白边）
# plt.show()
#
# #===============NDVI================
# #===============红波段===============
# with rasterio.open("D:\pypractice\S2B_MSIL2A_20260314T025539_N0512_R032_T50RKU_20260314T074442.SAFE\GRANULE\L2A_T50RKU_A047105_20260314T030221\IMG_DATA\R10m\T50RKU_20260314T025539_B04_10m.jp2") as src:
#     red = src.read(1).astype(float)
# #===============近红外波段===============
# with rasterio.open("D:\pypractice\S2B_MSIL2A_20260314T025539_N0512_R032_T50RKU_20260314T074442.SAFE\GRANULE\L2A_T50RKU_A047105_20260314T030221\IMG_DATA\R10m\T50RKU_20260314T025539_B08_10m.jp2") as src:
#     nir = src.read(1).astype(float)
# #============计算NDVI=================
# ndvi = (nir - red ) / ( nir + red + 1e-10)
# #=============显示NDWI图像============
# plt.figure(figsize = (10,8))#图像窗口
# #百分比拉伸，让图案对比度更强,但是本次图像效果很差，会让市区也显示为红色
# #vmin = np.percentile(ndwi,5)#2-5%之间的值为最暗色
# #vmax = np.percentile(ndwi,95)#95-98%之间的值为最亮色
# image = plt.imshow(ndvi , cmap = 'RdYlGn',vmin = -0.7, vmax = 0.8 )#以红黄绿渐变为主的图像
# plt.colorbar(image, label = 'NDVI Value')#色彩渐变条
# plt.title('NDVI')
# plt.axis('on')
# #========显示最大最小值，目的是根据这个手动调整最值==========
# # print("NDVI 最小值：",ndvi.min())
# # print("NDVI 最大值：",ndvi.max())
# #==========统计ndvi < 0像元占比==========================
# # negative_ratio = (ndvi < 0).sum() / ndvi.size * 100
# # print(f"NDVI < 0 的像元占比：{negative_ratio:.2f}%")
# plt.savefig('ndvi.png',dpi = 150,bbox_inches = 'tight')#设置分辨率与保存区域（分辨率为150；自动裁剪白边）
# plt.show()


# #接下来是组合对比显示
# #=====绿波段======
# with rasterio.open("D:\pypractice\S2B_MSIL2A_20260314T025539_N0512_R032_T50RKU_20260314T074442.SAFE\GRANULE\L2A_T50RKU_A047105_20260314T030221\IMG_DATA\R10m\T50RKU_20260314T025539_B03_10m.jp2") as src:
#     green = src.read(1).astype(float)
# #=====近红外波段=====
# with rasterio.open("D:\pypractice\S2B_MSIL2A_20260314T025539_N0512_R032_T50RKU_20260314T074442.SAFE\GRANULE\L2A_T50RKU_A047105_20260314T030221\IMG_DATA\R10m\T50RKU_20260314T025539_B08_10m.jp2") as src:
#     nir = src.read(1).astype(float)
# #======红波段========
# with rasterio.open("D:\pypractice\S2B_MSIL2A_20260314T025539_N0512_R032_T50RKU_20260314T074442.SAFE\GRANULE\L2A_T50RKU_A047105_20260314T030221\IMG_DATA\R10m\T50RKU_20260314T025539_B04_10m.jp2") as src:
#     red = src.read(1).astype(float)
# #==================计算指数==============
# ndvi = (nir - red) / (nir + red + 1e-10)
# ndwi = (green - nir) / (green + nir + 1e-10)
# #==============设置显示范围==============
# vmin_ndvi ,vmax_ndvi = -0.65,0.8
# vmin_ndwi ,vmax_ndwi =  -1.0,0.7
# #===============并排显示===============
# fig,(ax1 ,ax2) = plt.subplots(1,2,figsize = (14,7))
# im1 = ax1.imshow(ndvi ,cmap = "RdYlGn",vmin=vmin_ndvi, vmax = vmax_ndvi)
# ax1.set_title('NDVI')
# plt.colorbar(im1,ax = ax1,label = 'NDVI')
# im2 = ax2.imshow(ndwi ,cmap = "RdYlGn",vmin=vmin_ndwi, vmax = vmax_ndwi)
# ax2.set_title('NDWI')
# plt.colorbar(im2,ax = ax2,label = 'NDWI')
# #==========自动调整间距显示=============
# plt.tight_layout()
# plt.show()
# #============计算(NDVI-NDWI),进行协同分析=====================
# im3 = plt.imshow(ndvi - ndwi, cmap = 'RdYlGn',vmin = -1.0, vmax = 1.0 )
# plt.colorbar(im3, label = 'Difference Value')
# plt.title('Difference')
# plt.show()