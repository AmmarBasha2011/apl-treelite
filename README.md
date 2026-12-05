# مكتبة treelite للغة APL

مكتبة treelite للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `treelite`.

## التثبيت

```
عمار مكتبة تحميل treelite
```

أو من داخل مشروعك:

```apl
استورد treelite
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `treelite`، فلازم تكون متسطبة:

```
pip install treelite
```

## الكلمات اللي بتضيفها

**69 عنصراً عربياً** (الدوال: 69، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تريليت_جتيل_جتيل_GTIL_إعداد` | `treelite.gtil.gtil.GTILConfig` | دالة |
| `تريليت_جتيل_جتيل_GTIL_إعداد_إلى_جسون` | `treelite.gtil.gtil.GTILConfig.to_json` | دالة |
| `تريليت_جتيل_جتيل_بريديكت` | `treelite.gtil.gtil.predict` | دالة |
| `تريليت_جتيل_جتيل_بريديكت_بير_تري` | `treelite.gtil.gtil.predict_per_tree` | دالة |
| `تريليت_جتيل_جتيل_بريديكت_ليف` | `treelite.gtil.gtil.predict_leaf` | دالة |
| `تريليت_سكليرن_يسولاتيون_فوريست_كالكولات_ديبثس` | `treelite.sklearn.isolation_forest.calculate_depths` | دالة |
| `تريليت_سكليرن_يسولاتيون_فوريست_هارمونيك` | `treelite.sklearn.isolation_forest.harmonic` | دالة |
| `تريليت_سكليرن_يسولاتيون_فوريست_يكسبيكتيد_ديبث` | `treelite.sklearn.isolation_forest.expected_depth` | دالة |
| `تريليت_سكليرن_يكسبورتير_يكسبورت_موديل` | `treelite.sklearn.exporter.export_model` | دالة |
| `تريليت_سكليرن_يمبورت_موديل_ويث_موديل_بويلدير` | `treelite.sklearn.import_model_with_model_builder` | دالة |
| `تريليت_سكليرن_يمبورتير_اري_من_اريس` | `treelite.sklearn.importer.ArrayOfArrays` | دالة |
| `تريليت_سكليرن_يمبورتير_اري_من_اريس_أضف` | `treelite.sklearn.importer.ArrayOfArrays.add` | دالة |
| `تريليت_سكليرن_يمبورتير_اري_من_اريس_اس_ك_اري` | `treelite.sklearn.importer.ArrayOfArrays.as_c_array` | دالة |
| `تريليت_سكليرن_يمبورتير_يمبورت_موديل` | `treelite.sklearn.importer.import_model` | دالة |
| `تريليت_فرونتيند_حمّل_كسجبوست_موديل` | `treelite.frontend.load_xgboost_model` | دالة |
| `تريليت_فرونتيند_حمّل_كسجبوست_موديل_ليجاسي_بيناري` | `treelite.frontend.load_xgboost_model_legacy_binary` | دالة |
| `تريليت_فرونتيند_حمّل_ليغتجبم_موديل` | `treelite.frontend.load_lightgbm_model` | دالة |
| `تريليت_فرونتيند_فروم_كسجبوست` | `treelite.frontend.from_xgboost` | دالة |
| `تريليت_فرونتيند_فروم_كسجبوست_جسون` | `treelite.frontend.from_xgboost_json` | دالة |
| `تريليت_فرونتيند_فروم_كسجبوست_وبجسون` | `treelite.frontend.from_xgboost_ubjson` | دالة |
| `تريليت_فرونتيند_فروم_ليغتجبم` | `treelite.frontend.from_lightgbm` | دالة |
| `تريليت_كور_تريليت_خطأ` | `treelite.core.TreeliteError` | دالة |
| `تريليت_ليباث_تريليت_ليبراري_نوت_فاوند` | `treelite.libpath.TreeliteLibraryNotFound` | دالة |
| `تريليت_ليباث_جد_ليب_مسار` | `treelite.libpath.find_lib_path` | دالة |
| `تريليت_ليباث_جلب_كوستوم_ليباث` | `treelite.libpath.get_custom_libpath` | دالة |
| `تريليت_موديل_بويلدير_بوست_بروسيسور_فونك` | `treelite.model_builder.PostProcessorFunc` | دالة |
| `تريليت_موديل_بويلدير_بوست_بروسيسور_فونك_اسديكت` | `treelite.model_builder.PostProcessorFunc.asdict` | دالة |
| `تريليت_موديل_بويلدير_تري_انوتاتيون` | `treelite.model_builder.TreeAnnotation` | دالة |
| `تريليت_موديل_بويلدير_تري_انوتاتيون_اسديكت` | `treelite.model_builder.TreeAnnotation.asdict` | دالة |
| `تريليت_موديل_بويلدير_موديل_بويلدير` | `treelite.model_builder.ModelBuilder` | دالة |
| `تريليت_موديل_بويلدير_موديل_بويلدير_بدء_تري` | `treelite.model_builder.ModelBuilder.start_tree` | دالة |
| `تريليت_موديل_بويلدير_موديل_بويلدير_بدء_نود` | `treelite.model_builder.ModelBuilder.start_node` | دالة |
| `تريليت_موديل_بويلدير_موديل_بويلدير_بيانات_عدد` | `treelite.model_builder.ModelBuilder.data_count` | دالة |
| `تريليت_موديل_بويلدير_موديل_بويلدير_جين` | `treelite.model_builder.ModelBuilder.gain` | دالة |
| `تريليت_موديل_بويلدير_موديل_بويلدير_كاتيجوريكال_تيست` | `treelite.model_builder.ModelBuilder.categorical_test` | دالة |
| `تريليت_موديل_بويلدير_موديل_بويلدير_كوميت` | `treelite.model_builder.ModelBuilder.commit` | دالة |
| `تريليت_موديل_بويلدير_موديل_بويلدير_ليف` | `treelite.model_builder.ModelBuilder.leaf` | دالة |
| `تريليت_موديل_بويلدير_موديل_بويلدير_مجموع_هيس` | `treelite.model_builder.ModelBuilder.sum_hess` | دالة |
| `تريليت_موديل_بويلدير_موديل_بويلدير_نهاية_تري` | `treelite.model_builder.ModelBuilder.end_tree` | دالة |
| `تريليت_موديل_بويلدير_موديل_بويلدير_نهاية_نود` | `treelite.model_builder.ModelBuilder.end_node` | دالة |
| `تريليت_موديل_بويلدير_موديل_بويلدير_نوميريكال_تيست` | `treelite.model_builder.ModelBuilder.numerical_test` | دالة |
| `تريليت_موديل_بويلدير_ميتاداتا` | `treelite.model_builder.Metadata` | دالة |
| `تريليت_موديل_بويلدير_ميتاداتا_اسديكت` | `treelite.model_builder.Metadata.asdict` | دالة |
| `تريليت_موديل_تري_اكسيسور` | `treelite.model.TreeAccessor` | دالة |
| `تريليت_موديل_تري_اكسيسور_جلب_فيلد` | `treelite.model.TreeAccessor.get_field` | دالة |
| `تريليت_موديل_تري_اكسيسور_ضبط_فيلد` | `treelite.model.TreeAccessor.set_field` | دالة |
| `تريليت_موديل_موديل` | `treelite.model.Model` | دالة |
| `تريليت_موديل_موديل_جلب_تري_اكسيسور` | `treelite.model.Model.get_tree_accessor` | دالة |
| `تريليت_موديل_موديل_جلب_تري_ديبث` | `treelite.model.Model.get_tree_depth` | دالة |
| `تريليت_موديل_موديل_جلب_هيدير_اكسيسور` | `treelite.model.Model.get_header_accessor` | دالة |
| `تريليت_موديل_موديل_حمّل` | `treelite.model.Model.load` | دالة |
| `تريليت_موديل_موديل_ديسيرياليز` | `treelite.model.Model.deserialize` | دالة |
| `تريليت_موديل_موديل_ديسيرياليز_بايتات` | `treelite.model.Model.deserialize_bytes` | دالة |
| `تريليت_موديل_موديل_سيرياليز` | `treelite.model.Model.serialize` | دالة |
| `تريليت_موديل_موديل_سيرياليز_بايتات` | `treelite.model.Model.serialize_bytes` | دالة |
| `تريليت_موديل_موديل_فروم_كسجبوست` | `treelite.model.Model.from_xgboost` | دالة |
| `تريليت_موديل_موديل_فروم_كسجبوست_جسون` | `treelite.model.Model.from_xgboost_json` | دالة |
| `تريليت_موديل_موديل_فروم_ليغتجبم` | `treelite.model.Model.from_lightgbm` | دالة |
| `تريليت_موديل_موديل_فرّغ_اس_جسون` | `treelite.model.Model.dump_as_json` | دالة |
| `تريليت_موديل_موديل_كونكاتينات` | `treelite.model.Model.concatenate` | دالة |
| `تريليت_موديل_هيدير_اكسيسور` | `treelite.model.HeaderAccessor` | دالة |
| `تريليت_موديل_هيدير_اكسيسور_جلب_فيلد` | `treelite.model.HeaderAccessor.get_field` | دالة |
| `تريليت_موديل_هيدير_اكسيسور_ضبط_فيلد` | `treelite.model.HeaderAccessor.set_field` | دالة |
| `تريليت_وتيل_بايتات_فروم_نص_اند_حجم` | `treelite.util.bytes_from_string_and_size` | دالة |
| `تريليت_وتيل_بي_نص` | `treelite.util.py_str` | دالة |
| `تريليت_وتيل_تيبيستر_إلى_كتيبيس_نوع` | `treelite.util.typestr_to_ctypes_type` | دالة |
| `تريليت_وتيل_تيبيستر_إلى_نومبي_نوع` | `treelite.util.typestr_to_numpy_type` | دالة |
| `تريليت_وتيل_ك_اري` | `treelite.util.c_array` | دالة |
| `تريليت_وتيل_ك_نص` | `treelite.util.c_str` | دالة |
