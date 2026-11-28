# 遥感影像解译：Sentinel-2 NDVI / NDWI

用 Sentinel-2 L2A 的 10 m 波段计算归一化植被指数（NDVI）与归一化水体指数（NDWI），并按固定拉伸区间出图。

> 仓库定位：这是「遥感影像解译」链路的第一步——指数计算与专题图；分类、变化检测等后续步骤见 [后续计划](#后续计划)。

![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)
![rasterio](https://img.shields.io/badge/rasterio-GeoTIFF%20%2F%20JP2-4B8BBE)
![Sentinel-2](https://img.shields.io/badge/Data-Sentinel--2%20L2A-0B6E4F)
![Type](https://img.shields.io/badge/Type-Learning%20Project-lightgrey)

## 项目简介

这是一次最基础的遥感影像处理练习：**读波段 → 算指数 → 出图**。没有复杂的模型，重点是把栅格数据的读取、波段运算和可视化链路走通。

- **数据**：Sentinel-2 L2A，2026-03-14，tile `T50RKU`（武汉地区）
- **波段**：B03（绿）、B04（红）、B08（近红外），均为 10 m，无需重采样
- **输出**：NDVI 与 NDWI 两张专题图

## 成果展示

<p align="center">
  <img src="output/ndvi.png" width="48%" alt="NDVI 结果图">
  <img src="output/ndwi.png" width="48%" alt="NDWI 结果图">
</p>

> 左：NDVI（`RdYlGn`，拉伸 `[-0.7, 0.8]`）　右：NDWI（`Blues`，拉伸 `[-1.0, 0.7]`）

- **NDVI**：绿色越深表示植被越茂密；浅黄/橙色为建成区、裸地与水面。长江主河道与市区湖泊呈明显的低值带。
- **NDWI**：深蓝为水体，长江、湖泊与支流的轮廓清晰可辨。

从结果能直接读出武汉“水网密布、建成区与农田交错”的地表结构：NDVI 高值集中在郊区农田与林地，NDWI 高值沿长江与湖泊展开。

## 功能清单

| 脚本 | 功能 | 说明 |
| --- | --- | --- |
| `calculate.py` | 计算 NDVI / NDWI 并保存 PNG | 主程序：读取三个波段 → 指数运算 → 固定拉伸出图 |
| `open.py` | 读取真彩色（TCI）三波段并显示 | 练习用，主体代码以注释形式保留 |

`calculate.py` 内部拆成了几个小函数，便于复用与单测：

| 函数 | 作用 |
| --- | --- |
| `read_band(path)` | 用 `rasterio` 读单波段，转 `float` 数组 |
| `calc_ndvi(nir, red)` | `(NIR - Red) / (NIR + Red + 1e-10)` |
| `calc_ndwi(nir, green)` | `(Green - NIR) / (Green + NIR + 1e-10)` |
| `debug_info(ndvi, ndwi)` | 打印指数的最小/最大值，用于确定拉伸区间 |
| `save_image(...)` | 统一渲染：colormap、colorbar、坐标轴、150 dpi |

## 数据

| 项目 | 说明 |
| --- | --- |
| 产品 | Sentinel-2 L2A（大气校正后的地表反射率） |
| 获取时间 | 2026-03-14 |
| Tile | `T50RKU`（武汉及周边） |
| 分辨率 | 10 m |
| 使用波段 | B03 绿、B04 红、B08 近红外 |

数据体积较大，**不入库**。可以从 [Copernicus Data Space](https://dataspace.copernicus.eu/) 或 [Copernicus Browser](https://browser.dataspace.copernicus.eu/) 下载同区域的 L2A 产品，解压后取 `GRANULE/.../IMG_DATA/R10m/` 下的 `.jp2` 波段。

## 快速开始

```bash
git clone https://github.com/mmmhhc/rs-image-interpretation.git
cd rs-image-interpretation
pip install -r requirements.txt
```

1. 修改 `calculate.py` 顶部的三个路径：

```python
red_path   = r"...\T50RKU_20260314T025539_B04_10m.jp2"
green_path = r"...\T50RKU_20260314T025539_B03_10m.jp2"
nir_path   = r"...\T50RKU_20260314T025539_B08_10m.jp2"
```

2. 运行：

```bash
python calculate.py
```

3. 结果保存在 `output/ndvi.png`、`output/ndwi.png`，终端会同时打印两个指数的取值范围。

## 方法说明

### 指数公式

```text
NDVI = (NIR - Red) / (NIR + Red + 1e-10)
NDWI = (Green - NIR) / (Green + NIR + 1e-10)
```

- NDVI 取值 `[-1, 1]`：植被越密越高，水体与云通常为负。
- NDWI（McFeeters）取值 `[-1, 1]`：水体为正，植被与土壤通常为负或接近 0。
- 分母加 `1e-10` 是为了避免除零。
- 乘性缩放系数（`1e-4`）在比值里会约掉，但 2022 年之后的 L2A 产品（baseline 04.00 起）还带有 `-1000` 的加性偏移 `BOA_ADD_OFFSET`，严格来说应先转成反射率再算指数；本脚本为了简洁直接用 DN，结果会有轻微偏差。

### 拉伸区间

`plt.imshow` 的 `vmin/vmax` 是固定写死的：

| 指数 | colormap | vmin | vmax |
| --- | --- | --- | --- |
| NDVI | `RdYlGn` | -0.7 | 0.8 |
| NDWI | `Blues` | -1.0 | 0.7 |

固定区间的好处是同一套配色在不同影像之间可比；代价是遇到云多、季节差异大的影像需要重新看 `debug_info` 的输出再调。早期也试过用 5%–95% 分位数自动拉伸，但在城区影像上会把建成区也压成红色，效果反而更差。

## 目录结构

```text
rs-image-interpretation/
├── README.md
├── requirements.txt
├── .gitignore
├── calculate.py        # 主程序：NDVI / NDWI
├── open.py             # 读取 TCI 真彩色（练习）
├── output/
│   ├── ndvi.png
│   └── ndwi.png
└── notes/              # NumPy / Python 基础速查
    ├── NumPy.txt
    ├── numpy_1.txt
    └── python.txt
```

## 已知限制

- 三个波段路径是作者本机的绝对路径，换机器必须改。
- 没有云掩膜（SCL）和无效值处理，云与云影会被算进指数。
- 只输出 PNG，没有导出带地理参考的 GeoTIFF / COG。
- 固定拉伸区间，跨季节、跨区域使用需要重新定标。
- 直接使用 DN 计算，未处理 L2A 的 `BOA_ADD_OFFSET`（-1000），指数会有轻微偏差。
- 单景处理，没有批量与命令行参数。

## 后续计划

- [ ] `argparse` 接收波段路径与输出目录，去掉硬编码
- [ ] 用 SCL 波段做云掩膜，并处理 `0` 值背景
- [ ] 导出 GeoTIFF（保留 CRS 与 transform），方便在 QGIS 里叠加
- [ ] 批量处理一个时间序列，观察 NDVI 的季节变化
- [ ] 补充 NDBI / NDMI / EVI / NDRE 等指数

## 说明

- 数据来源：Sentinel-2（ESA Copernicus）。
- 本项目为个人学习记录，未指定开源协议；转载请注明出处。
