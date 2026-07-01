# DİJİTAL GÖRÜNTÜ ÇÖZÜMLEME DERSİ

## bütünleme Projesi Raporu

### **YOLOv8 Kullanılarak İş Güvenliği Ekipmanlarının Tespiti**

**Hazırlayan:**
JOOD ALALI

---

# 1. Giriş

Teknolojinin gelişmesiyle birlikte yapay zekâ ve görüntü işleme sistemleri birçok alanda kullanılmaya başlanmıştır. Özellikle iş güvenliği alanında çalışanların güvenliğini sağlamak için görüntü işleme tabanlı sistemler büyük önem taşımaktadır.

Bu projede, çalışanların baret ve güvenlik yeleği kullanıp kullanmadığını tespit edebilen bir sistem geliştirilmiştir. Projede YOLOv8 modeli kullanılarak görüntüler üzerinde nesne tespiti yapılmıştır.

---

# 2. Projenin Amacı

Bu projenin amacı, iş güvenliği kurallarına uyulup uyulmadığını otomatik olarak kontrol edebilen bir sistem geliştirmektir.

Sistem aşağıdaki nesneleri tespit etmektedir:

* Person (Çalışan)
* Helmet (Baret)
* Vest (Güvenlik Yeleği)

Bu sayede çalışanların koruyucu ekipman kullanıp kullanmadığı hızlı ve doğru şekilde belirlenebilmektedir.

---

# 3. Kullanılan Teknolojiler

Projede aşağıdaki yazılım ve kütüphaneler kullanılmıştır.

* Python
* Ultralytics YOLOv8
* OpenCV
* PyTorch
* Visual Studio Code

Model eğitimi sırasında GPU desteğinden yararlanılmıştır.

---

# 4. Veri Seti

Projede iş güvenliği görüntülerinden oluşan bir veri seti kullanılmıştır.

Veriler eğitim (train), doğrulama (validation) ve test olmak üzere farklı klasörlere ayrılmıştır.

Her görüntü için YOLO formatında etiket dosyaları hazırlanmıştır.

Model toplam üç sınıf üzerinde eğitilmiştir.

* Person
* Helmet
* Vest

---

# 5. Model Eğitimi

Model YOLOv8 kullanılarak eğitilmiştir.

Eğitim sırasında model, görüntülerde bulunan nesneleri öğrenmiş ve her eğitim adımında doğruluk oranı artırılmaya çalışılmıştır.

Eğitim sonunda aşağıdaki dosyalar oluşturulmuştur.

* best.pt
* last.pt
* results.png
* confusion_matrix.png
* PR Curve
* F1 Curve
* Precision Curve
* Recall Curve

Bu dosyalar model performansını değerlendirmek için kullanılmıştır.

---

# 6. Sonuçların Değerlendirilmesi

Elde edilen sonuçlara göre model, çalışanları, baretleri ve güvenlik yeleklerini başarılı şekilde tespit edebilmektedir.

**Results.png** dosyasında eğitim sürecindeki başarı oranları görülmektedir.

**Confusion Matrix** modeli hangi sınıfları doğru veya yanlış tahmin ettiğini göstermektedir.

**Precision** değeri modelin doğru tahmin oranını ifade eder.

**Recall** değeri ise gerçek nesnelerin ne kadarının doğru bulunduğunu göstermektedir.

F1 eğrisi Precision ve Recall değerlerinin dengeli olduğunu göstermektedir.

Genel olarak model başarılı sonuçlar vermiştir.

---

# 7. Karşılaşılan Problemler

Proje sırasında bazı problemlerle karşılaşılmıştır.

* Veri setinin hazırlanması zaman almıştır.
* Etiketleme işlemleri dikkat gerektirmiştir.
* Model eğitimi uzun sürmüştür.
* Bazı görüntülerde ışık ve açı farklılıkları doğruluğu etkilemiştir.

Bu problemler gerekli düzenlemeler yapılarak büyük ölçüde giderilmiştir.

---

# 8. Sonuç

Bu projede YOLOv8 kullanılarak iş güvenliği ekipmanlarını tespit eden bir görüntü işleme sistemi geliştirilmiştir.

Model, Person, Helmet ve Vest sınıflarını başarılı şekilde tanıyabilmektedir.

Bu sistem şantiyeler, fabrikalar ve endüstriyel çalışma alanlarında iş güvenliğinin artırılmasına yardımcı olabilir.

İlerleyen çalışmalarda daha büyük veri setleri kullanılarak modelin doğruluk oranı daha da geliştirilebilir.

---

# Kaynakça

1. Ultralytics YOLOv8 Documentation
2. Python Documentation
3. OpenCV Documentation
4. PyTorch Documentation
5. Redmon, J. *You Only Look Once (YOLO)*
