Last updated: 2026-12-04

# مكتبة yacs للغة APL

مكتبة yacs للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `yacs`.

## التثبيت

```
عمار مكتبة تحميل yacs
```

أو من داخل مشروعك:

```apl
استورد yacs
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `yacs`، فلازم تكون متسطبة:

```
pip install yacs
```

## الكلمات اللي بتضيفها

**21 عنصراً عربياً** (الدوال: 17، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ياكس_إعداد_كفج_نود` | `yacs.config.CfgNode` | دالة |
| `ياكس_إعداد_كفج_نود_حمّل_كفج` | `yacs.config.CfgNode.load_cfg` | دالة |
| `ياكس_إعداد_كفج_نود_ديفروست` | `yacs.config.CfgNode.defrost` | دالة |
| `ياكس_إعداد_كفج_نود_ريجيستير_ديبريكاتيد_مفتاح` | `yacs.config.CfgNode.register_deprecated_key` | دالة |
| `ياكس_إعداد_كفج_نود_ريجيستير_ريناميد_مفتاح` | `yacs.config.CfgNode.register_renamed_key` | دالة |
| `ياكس_إعداد_كفج_نود_ريس_مفتاح_رينام_خطأ` | `yacs.config.CfgNode.raise_key_rename_error` | دالة |
| `ياكس_إعداد_كفج_نود_ضبط_جديد_الويد` | `yacs.config.CfgNode.set_new_allowed` | دالة |
| `ياكس_إعداد_كفج_نود_فريز` | `yacs.config.CfgNode.freeze` | دالة |
| `ياكس_إعداد_كفج_نود_فرّغ` | `yacs.config.CfgNode.dump` | دالة |
| `ياكس_إعداد_كفج_نود_كلون` | `yacs.config.CfgNode.clone` | دالة |
| `ياكس_إعداد_كفج_نود_مفتاح_هل_ديبريكاتيد` | `yacs.config.CfgNode.key_is_deprecated` | دالة |
| `ياكس_إعداد_كفج_نود_مفتاح_هل_ريناميد` | `yacs.config.CfgNode.key_is_renamed` | دالة |
| `ياكس_إعداد_كفج_نود_ميرج_فروم_قائمة` | `yacs.config.CfgNode.merge_from_list` | دالة |
| `ياكس_إعداد_كفج_نود_ميرج_فروم_ملف` | `yacs.config.CfgNode.merge_from_file` | دالة |
| `ياكس_إعداد_كفج_نود_ميرج_فروم_وثير_كفج` | `yacs.config.CfgNode.merge_from_other_cfg` | دالة |
| `ياكس_إعداد_كفج_نود_هل_جديد_الويد` | `yacs.config.CfgNode.is_new_allowed` | دالة |
| `ياكس_إعداد_كفج_نود_هل_فروزين` | `yacs.config.CfgNode.is_frozen` | دالة |
| `ياكس_إعداد_كفج_نود_NEW_الويد` | `yacs.config.CfgNode.NEW_ALLOWED` | ثابت |
| `ياكس_إعداد_كفج_نود_ديبريكاتيد_KEYS` | `yacs.config.CfgNode.DEPRECATED_KEYS` | ثابت |
| `ياكس_إعداد_كفج_نود_ريناميد_KEYS` | `yacs.config.CfgNode.RENAMED_KEYS` | ثابت |
| `ياكس_إعداد_كفج_نود_يموتابل` | `yacs.config.CfgNode.IMMUTABLE` | ثابت |
