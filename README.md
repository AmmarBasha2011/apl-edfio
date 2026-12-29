Last updated: 2026-12-05

# مكتبة edfio للغة APL

مكتبة edfio للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `edfio`.

## التثبيت

```
عمار مكتبة تحميل edfio
```

أو من داخل مشروعك:

```apl
استورد edfio
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `edfio`، فلازم تكون متسطبة:

```
pip install edfio
```

## الكلمات اللي بتضيفها

**12 عنصراً عربياً** (الدوال: 12، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يدفيو_يدف_اقرأ_بدف` | `edfio.edf.read_bdf` | دالة |
| `يدفيو_يدف_اقرأ_يدف` | `edfio.edf.read_edf` | دالة |
| `يدفيو_يدف_انوتاتيونس_يدف_انوتاتيون` | `edfio.edf_annotations.EdfAnnotation` | دالة |
| `يدفيو_يدف_بدف` | `edfio.edf.Bdf` | دالة |
| `يدفيو_يدف_سيجنال_بدف_سيجنال` | `edfio.edf_signal.BdfSignal` | دالة |
| `يدفيو_يدف_سيجنال_يدف_سيجنال` | `edfio.edf_signal.EdfSignal` | دالة |
| `يدفيو_يدف_هيدير_انونيميزيد_تاريخ_خطأ` | `edfio.edf_header.AnonymizedDateError` | دالة |
| `يدفيو_يدف_هيدير_باتينت` | `edfio.edf_header.Patient` | دالة |
| `يدفيو_يدف_هيدير_باتينت_جلب_سوبفيلد` | `edfio.edf_header.Patient.get_subfield` | دالة |
| `يدفيو_يدف_هيدير_ريكوردينج` | `edfio.edf_header.Recording` | دالة |
| `يدفيو_يدف_هيدير_ريكوردينج_جلب_سوبفيلد` | `edfio.edf_header.Recording.get_subfield` | دالة |
| `يدفيو_يدف_يدف` | `edfio.edf.Edf` | دالة |
