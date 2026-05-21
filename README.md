# Count Objects in an Image — OpenCV Computer Vision

A computer vision project that automatically counts objects (vehicles, shapes, etc.) in images using OpenCV contour detection and image processing techniques, with a Streamlit web application for interactive object counting.

---

## English

### About

This project uses OpenCV's contour detection pipeline to count discrete objects in an image. The workflow applies grayscale conversion, Gaussian blur, Canny edge detection, and contour finding to identify and count individual objects. The sample image (`cars.jpg`) demonstrates vehicle counting in a parking lot scene. The Streamlit app allows users to upload their own images and receive an object count.

### Features

- Contour-based object counting using OpenCV
- Image preprocessing: grayscale, Gaussian blur, Canny edge detection
- Contour filtering by area to remove noise
- Sample image: `cars.jpg` (parking lot)
- Streamlit web app for uploading images and counting objects

### Dataset / Sample

| File | Size | Status |
|---|---|---|
| `cars.jpg` | 123 KB | ✅ Included |

Sample parking lot image for demonstrating vehicle counting.

### Tech Stack

```
Input Image
→ Grayscale Conversion
→ Gaussian Blur
→ Canny Edge Detection
→ Contour Detection (OpenCV)
→ Object Count
```

**Tech Stack:** Python · OpenCV · NumPy · Pillow · matplotlib · Streamlit

### How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

Upload any image in the Streamlit app to count the detected objects.

### Requirements

```
opencv-python
numpy
Pillow
matplotlib
streamlit
```

---

## Türkçe

### Hakkında

Bu proje, bir görüntüdeki ayrık nesneleri saymak için OpenCV'nin kontur tespiti hattını kullanır. İş akışı, bireysel nesneleri tanımlamak ve saymak için gri tonlama dönüşümü, Gaussian bulanıklaştırma, Canny kenar tespiti ve kontur bulmayı uygular. Örnek görüntü (`cars.jpg`), bir otopark sahnesinde araç sayımını gösterir.

### Özellikler

- OpenCV kullanarak kontur tabanlı nesne sayımı
- Görüntü ön işleme: gri tonlama, Gaussian bulanıklaştırma, Canny kenar tespiti
- Gürültüyü gidermek için alana göre kontur filtreleme
- Örnek görüntü: `cars.jpg` (otopark)
- Görüntü yükleme ve nesne sayımı için Streamlit web uygulaması

### Veri Seti / Örnek

| Dosya | Boyut | Durum |
|---|---|---|
| `cars.jpg` | 123 KB | ✅ Dahil |

Araç sayımını göstermek için örnek otopark görüntüsü.

### Teknoloji Yığını

```
Giriş Görüntüsü
→ Gri Tonlama Dönüşümü
→ Gaussian Bulanıklaştırma
→ Canny Kenar Tespiti
→ Kontur Tespiti (OpenCV)
→ Nesne Sayısı
```

**Teknoloji Yığını:** Python · OpenCV · NumPy · Pillow · matplotlib · Streamlit

### Nasıl Çalıştırılır

```bash
pip install -r requirements.txt
streamlit run app.py
```

Tespit edilen nesneleri saymak için Streamlit uygulamasına herhangi bir görüntü yükleyin.

### Gereksinimler

```
opencv-python
numpy
Pillow
matplotlib
streamlit
```
