Last updated: 2026-12-17

# مكتبة rpds للغة APL

مكتبة rpds للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rpds`.

## التثبيت

```
عمار مكتبة تحميل rpds
```

أو من داخل مشروعك:

```apl
استورد rpds
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rpds`، فلازم تكون متسطبة:

```
pip install rpds-py
```

## الكلمات اللي بتضيفها

**32 عنصراً عربياً** (الدوال: 32، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ربدس_ستاك` | `rpds.Stack` | دالة |
| `ربدس_ستاك_اسحب` | `rpds.Stack.pop` | دالة |
| `ربدس_ستاك_اطّلع` | `rpds.Stack.peek` | دالة |
| `ربدس_ستاك_بوش` | `rpds.Stack.push` | دالة |
| `ربدس_قائمة` | `rpds.List` | دالة |
| `ربدس_قائمة_أسقط_أول` | `rpds.List.drop_first` | دالة |
| `ربدس_قائمة_بوش_فرونت` | `rpds.List.push_front` | دالة |
| `ربدس_كويوي` | `rpds.Queue` | دالة |
| `ربدس_كويوي_اطّلع` | `rpds.Queue.peek` | دالة |
| `ربدس_كويوي_ديكويوي` | `rpds.Queue.dequeue` | دالة |
| `ربدس_كويوي_هل_يمبتي` | `rpds.Queue.is_empty` | دالة |
| `ربدس_كويوي_ينكويوي` | `rpds.Queue.enqueue` | دالة |
| `ربدس_هاش_تري_ضبط` | `rpds.HashTrieSet` | دالة |
| `ربدس_هاش_تري_ضبط_أدرج` | `rpds.HashTrieSet.insert` | دالة |
| `ربدس_هاش_تري_ضبط_اتحاد` | `rpds.HashTrieSet.union` | دالة |
| `ربدس_هاش_تري_ضبط_احذف` | `rpds.HashTrieSet.remove` | دالة |
| `ربدس_هاش_تري_ضبط_تجاهل` | `rpds.HashTrieSet.discard` | دالة |
| `ربدس_هاش_تري_ضبط_تقاطع` | `rpds.HashTrieSet.intersection` | دالة |
| `ربدس_هاش_تري_ضبط_حدّث` | `rpds.HashTrieSet.update` | دالة |
| `ربدس_هاش_تري_ضبط_فرق` | `rpds.HashTrieSet.difference` | دالة |
| `ربدس_هاش_تري_ضبط_متماثل_فرق` | `rpds.HashTrieSet.symmetric_difference` | دالة |
| `ربدس_هاش_تري_طبّق` | `rpds.HashTrieMap` | دالة |
| `ربدس_هاش_تري_طبّق_أدرج` | `rpds.HashTrieMap.insert` | دالة |
| `ربدس_هاش_تري_طبّق_احذف` | `rpds.HashTrieMap.remove` | دالة |
| `ربدس_هاش_تري_طبّق_تجاهل` | `rpds.HashTrieMap.discard` | دالة |
| `ربدس_هاش_تري_طبّق_جلب` | `rpds.HashTrieMap.get` | دالة |
| `ربدس_هاش_تري_طبّق_حدّث` | `rpds.HashTrieMap.update` | دالة |
| `ربدس_هاش_تري_طبّق_عناصر` | `rpds.HashTrieMap.items` | دالة |
| `ربدس_هاش_تري_طبّق_فرومكيس` | `rpds.HashTrieMap.fromkeys` | دالة |
| `ربدس_هاش_تري_طبّق_قيم` | `rpds.HashTrieMap.values` | دالة |
| `ربدس_هاش_تري_طبّق_كونفيرت` | `rpds.HashTrieMap.convert` | دالة |
| `ربدس_هاش_تري_طبّق_مفاتيح` | `rpds.HashTrieMap.keys` | دالة |
