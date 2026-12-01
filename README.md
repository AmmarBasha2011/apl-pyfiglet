# مكتبة pyfiglet للغة APL

الكتابة الفنية بالحروف. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyfiglet`.

## التثبيت

```
عمار مكتبة تحميل pyfiglet
```

أو من داخل مشروعك:

```apl
استورد pyfiglet
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyfiglet`، فلازم تكون متسطبة:

```
pip install pyfiglet
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 58، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيجلت_بارس_كولور` | `pyfiglet.parse_color` | دالة |
| `فيجلت_برينت_فيجليت` | `pyfiglet.print_figlet` | دالة |
| `فيجلت_حرف_نوت_برينتيد` | `pyfiglet.CharNotPrinted` | دالة |
| `فيجلت_فونت_خطأ` | `pyfiglet.FontError` | دالة |
| `فيجلت_فونت_نوت_فاوند` | `pyfiglet.FontNotFound` | دالة |
| `فيجلت_فيجليت` | `pyfiglet.Figlet` | دالة |
| `فيجلت_فيجليت_بويلدير` | `pyfiglet.FigletBuilder` | دالة |
| `فيجلت_فيجليت_بويلدير_أضف_حرف_إلى_ضرب` | `pyfiglet.FigletBuilder.addCharToProduct` | دالة |
| `فيجلت_فيجليت_بويلدير_أضف_كور_حرف_رو_إلى_بوفير_رو` | `pyfiglet.FigletBuilder.addCurCharRowToBufferRow` | دالة |
| `فيجلت_فيجليت_بويلدير_بلانك_يكسيست` | `pyfiglet.FigletBuilder.blankExist` | دالة |
| `فيجلت_فيجليت_بويلدير_جلب_آخر_بلانك` | `pyfiglet.FigletBuilder.getLastBlank` | دالة |
| `فيجلت_فيجليت_بويلدير_جلب_حرف_عند` | `pyfiglet.FigletBuilder.getCharAt` | دالة |
| `فيجلت_فيجليت_بويلدير_جلب_حرف_ويدث_عند` | `pyfiglet.FigletBuilder.getCharWidthAt` | دالة |
| `فيجلت_فيجليت_بويلدير_جلب_كور_حرف` | `pyfiglet.FigletBuilder.getCurChar` | دالة |
| `فيجلت_فيجليت_بويلدير_جلب_كور_ويدث` | `pyfiglet.FigletBuilder.getCurWidth` | دالة |
| `فيجلت_فيجليت_بويلدير_جلب_يسار_سموشيد_حرف` | `pyfiglet.FigletBuilder.getLeftSmushedChar` | دالة |
| `فيجلت_فيجليت_بويلدير_جو_إلى_التالي_حرف` | `pyfiglet.FigletBuilder.goToNextChar` | دالة |
| `فيجلت_فيجليت_بويلدير_جوستيفي_نص` | `pyfiglet.FigletBuilder.justifyString` | دالة |
| `فيجلت_فيجليت_بويلدير_حدّث_سموشيد_حرف_ين_يسار_بوفير` | `pyfiglet.FigletBuilder.updateSmushedCharInLeftBuffer` | دالة |
| `فيجلت_فيجليت_بويلدير_ريبلاك_هاردبلانكس` | `pyfiglet.FigletBuilder.replaceHardblanks` | دالة |
| `فيجلت_فيجليت_بويلدير_ريتورن_ضرب` | `pyfiglet.FigletBuilder.returnProduct` | دالة |
| `فيجلت_فيجليت_بويلدير_سموش_اماونت` | `pyfiglet.FigletBuilder.smushAmount` | دالة |
| `فيجلت_فيجليت_بويلدير_سموش_تشارس` | `pyfiglet.FigletBuilder.smushChars` | دالة |
| `فيجلت_فيجليت_بويلدير_سموش_رو` | `pyfiglet.FigletBuilder.smushRow` | دالة |
| `فيجلت_فيجليت_بويلدير_فلوش_آخر_بوفير` | `pyfiglet.FigletBuilder.flushLastBuffer` | دالة |
| `فيجلت_فيجليت_بويلدير_فورمات_ضرب` | `pyfiglet.FigletBuilder.formatProduct` | دالة |
| `فيجلت_فيجليت_بويلدير_كوت_بوفير_عند_آخر_بلانك` | `pyfiglet.FigletBuilder.cutBufferAtLastBlank` | دالة |
| `فيجلت_فيجليت_بويلدير_كوت_بوفير_عند_آخر_حرف` | `pyfiglet.FigletBuilder.cutBufferAtLastChar` | دالة |
| `فيجلت_فيجليت_بويلدير_كوت_بوفير_كومون` | `pyfiglet.FigletBuilder.cutBufferCommon` | دالة |
| `فيجلت_فيجليت_بويلدير_كورينت_سموش_اماونت` | `pyfiglet.FigletBuilder.currentSmushAmount` | دالة |
| `فيجلت_فيجليت_بويلدير_هاندل_جديد_سطر` | `pyfiglet.FigletBuilder.handleNewLine` | دالة |
| `فيجلت_فيجليت_بويلدير_هل_نوت_فينيشيد` | `pyfiglet.FigletBuilder.isNotFinished` | دالة |
| `فيجلت_فيجليت_جلب_فونتس` | `pyfiglet.Figlet.getFonts` | دالة |
| `فيجلت_فيجليت_خطأ` | `pyfiglet.FigletError` | دالة |
| `فيجلت_فيجليت_ريندير_نص` | `pyfiglet.Figlet.renderText` | دالة |
| `فيجلت_فيجليت_رينديرينج_ينجين` | `pyfiglet.FigletRenderingEngine` | دالة |
| `فيجلت_فيجليت_رينديرينج_ينجين_ريندير` | `pyfiglet.FigletRenderingEngine.render` | دالة |
| `فيجلت_فيجليت_ضبط_فونت` | `pyfiglet.Figlet.setFont` | دالة |
| `فيجلت_فيجليت_ضرب` | `pyfiglet.FigletProduct` | دالة |
| `فيجلت_فيجليت_ضرب_ألحق` | `pyfiglet.FigletProduct.append` | دالة |
| `فيجلت_فيجليت_ضرب_جلب_نص` | `pyfiglet.FigletProduct.getString` | دالة |
| `فيجلت_فيجليت_فورمات` | `pyfiglet.figlet_format` | دالة |
| `فيجلت_فيجليت_فونت` | `pyfiglet.FigletFont` | دالة |
| `فيجلت_فيجليت_فونت_بريلود_فونت` | `pyfiglet.FigletFont.preloadFont` | دالة |
| `فيجلت_فيجليت_فونت_جلب_فونتس` | `pyfiglet.FigletFont.getFonts` | دالة |
| `فيجلت_فيجليت_فونت_حمّل_فونت` | `pyfiglet.FigletFont.loadFont` | دالة |
| `فيجلت_فيجليت_فونت_معلومات_فونت` | `pyfiglet.FigletFont.infoFont` | دالة |
| `فيجلت_فيجليت_فونت_هل_فاليد_فونت` | `pyfiglet.FigletFont.isValidFont` | دالة |
| `فيجلت_فيجليت_فونت_ينستال_فونتس` | `pyfiglet.FigletFont.installFonts` | دالة |
| `فيجلت_فيجليت_نص` | `pyfiglet.FigletString` | دالة |
| `فيجلت_فيجليت_نص_اعكس` | `pyfiglet.FigletString.reverse` | دالة |
| `فيجلت_فيجليت_نص_جديد_فروم_قائمة` | `pyfiglet.FigletString.newFromList` | دالة |
| `فيجلت_فيجليت_نص_ستريب_سوراوندينج_نيولينيس` | `pyfiglet.FigletString.strip_surrounding_newlines` | دالة |
| `فيجلت_فيجليت_نص_فليب` | `pyfiglet.FigletString.flip` | دالة |
| `فيجلت_فيجليت_نص_نورماليز_سوراوندينج_نيولينيس` | `pyfiglet.FigletString.normalize_surrounding_newlines` | دالة |
| `فيجلت_كولور_إلى_انسي` | `pyfiglet.color_to_ansi` | دالة |
| `فيجلت_مين` | `pyfiglet.main` | دالة |
| `فيجلت_ينفاليد_كولور` | `pyfiglet.InvalidColor` | دالة |
| `فيجلت_RESET_كولورس` | `pyfiglet.RESET_COLORS` | ثابت |
| `فيجلت_افتراضي_FONT` | `pyfiglet.DEFAULT_FONT` | ثابت |
| `فيجلت_شاريد_ديريكتوري` | `pyfiglet.SHARED_DIRECTORY` | ثابت |
