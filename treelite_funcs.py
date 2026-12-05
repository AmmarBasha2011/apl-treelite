"""مولّد تلقائياً — مكتبة treelite لـ APL.

مكتبة treelite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية treelite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TREELITE_FUNCS = {
    "تريليت_جتيل_جتيل_GTIL_إعداد": "treelite.gtil.gtil.GTILConfig",
    "تريليت_جتيل_جتيل_GTIL_إعداد_إلى_جسون": "treelite.gtil.gtil.GTILConfig.to_json",
    "تريليت_جتيل_جتيل_بريديكت": "treelite.gtil.gtil.predict",
    "تريليت_جتيل_جتيل_بريديكت_بير_تري": "treelite.gtil.gtil.predict_per_tree",
    "تريليت_جتيل_جتيل_بريديكت_ليف": "treelite.gtil.gtil.predict_leaf",
    "تريليت_سكليرن_يسولاتيون_فوريست_كالكولات_ديبثس": "treelite.sklearn.isolation_forest.calculate_depths",
    "تريليت_سكليرن_يسولاتيون_فوريست_هارمونيك": "treelite.sklearn.isolation_forest.harmonic",
    "تريليت_سكليرن_يسولاتيون_فوريست_يكسبيكتيد_ديبث": "treelite.sklearn.isolation_forest.expected_depth",
    "تريليت_سكليرن_يكسبورتير_يكسبورت_موديل": "treelite.sklearn.exporter.export_model",
    "تريليت_سكليرن_يمبورت_موديل_ويث_موديل_بويلدير": "treelite.sklearn.import_model_with_model_builder",
    "تريليت_سكليرن_يمبورتير_اري_من_اريس": "treelite.sklearn.importer.ArrayOfArrays",
    "تريليت_سكليرن_يمبورتير_اري_من_اريس_أضف": "treelite.sklearn.importer.ArrayOfArrays.add",
    "تريليت_سكليرن_يمبورتير_اري_من_اريس_اس_ك_اري": "treelite.sklearn.importer.ArrayOfArrays.as_c_array",
    "تريليت_سكليرن_يمبورتير_يمبورت_موديل": "treelite.sklearn.importer.import_model",
    "تريليت_فرونتيند_حمّل_كسجبوست_موديل": "treelite.frontend.load_xgboost_model",
    "تريليت_فرونتيند_حمّل_كسجبوست_موديل_ليجاسي_بيناري": "treelite.frontend.load_xgboost_model_legacy_binary",
    "تريليت_فرونتيند_حمّل_ليغتجبم_موديل": "treelite.frontend.load_lightgbm_model",
    "تريليت_فرونتيند_فروم_كسجبوست": "treelite.frontend.from_xgboost",
    "تريليت_فرونتيند_فروم_كسجبوست_جسون": "treelite.frontend.from_xgboost_json",
    "تريليت_فرونتيند_فروم_كسجبوست_وبجسون": "treelite.frontend.from_xgboost_ubjson",
    "تريليت_فرونتيند_فروم_ليغتجبم": "treelite.frontend.from_lightgbm",
    "تريليت_كور_تريليت_خطأ": "treelite.core.TreeliteError",
    "تريليت_ليباث_تريليت_ليبراري_نوت_فاوند": "treelite.libpath.TreeliteLibraryNotFound",
    "تريليت_ليباث_جد_ليب_مسار": "treelite.libpath.find_lib_path",
    "تريليت_ليباث_جلب_كوستوم_ليباث": "treelite.libpath.get_custom_libpath",
    "تريليت_موديل_بويلدير_بوست_بروسيسور_فونك": "treelite.model_builder.PostProcessorFunc",
    "تريليت_موديل_بويلدير_بوست_بروسيسور_فونك_اسديكت": "treelite.model_builder.PostProcessorFunc.asdict",
    "تريليت_موديل_بويلدير_تري_انوتاتيون": "treelite.model_builder.TreeAnnotation",
    "تريليت_موديل_بويلدير_تري_انوتاتيون_اسديكت": "treelite.model_builder.TreeAnnotation.asdict",
    "تريليت_موديل_بويلدير_موديل_بويلدير": "treelite.model_builder.ModelBuilder",
    "تريليت_موديل_بويلدير_موديل_بويلدير_بدء_تري": "treelite.model_builder.ModelBuilder.start_tree",
    "تريليت_موديل_بويلدير_موديل_بويلدير_بدء_نود": "treelite.model_builder.ModelBuilder.start_node",
    "تريليت_موديل_بويلدير_موديل_بويلدير_بيانات_عدد": "treelite.model_builder.ModelBuilder.data_count",
    "تريليت_موديل_بويلدير_موديل_بويلدير_جين": "treelite.model_builder.ModelBuilder.gain",
    "تريليت_موديل_بويلدير_موديل_بويلدير_كاتيجوريكال_تيست": "treelite.model_builder.ModelBuilder.categorical_test",
    "تريليت_موديل_بويلدير_موديل_بويلدير_كوميت": "treelite.model_builder.ModelBuilder.commit",
    "تريليت_موديل_بويلدير_موديل_بويلدير_ليف": "treelite.model_builder.ModelBuilder.leaf",
    "تريليت_موديل_بويلدير_موديل_بويلدير_مجموع_هيس": "treelite.model_builder.ModelBuilder.sum_hess",
    "تريليت_موديل_بويلدير_موديل_بويلدير_نهاية_تري": "treelite.model_builder.ModelBuilder.end_tree",
    "تريليت_موديل_بويلدير_موديل_بويلدير_نهاية_نود": "treelite.model_builder.ModelBuilder.end_node",
    "تريليت_موديل_بويلدير_موديل_بويلدير_نوميريكال_تيست": "treelite.model_builder.ModelBuilder.numerical_test",
    "تريليت_موديل_بويلدير_ميتاداتا": "treelite.model_builder.Metadata",
    "تريليت_موديل_بويلدير_ميتاداتا_اسديكت": "treelite.model_builder.Metadata.asdict",
    "تريليت_موديل_تري_اكسيسور": "treelite.model.TreeAccessor",
    "تريليت_موديل_تري_اكسيسور_جلب_فيلد": "treelite.model.TreeAccessor.get_field",
    "تريليت_موديل_تري_اكسيسور_ضبط_فيلد": "treelite.model.TreeAccessor.set_field",
    "تريليت_موديل_موديل": "treelite.model.Model",
    "تريليت_موديل_موديل_جلب_تري_اكسيسور": "treelite.model.Model.get_tree_accessor",
    "تريليت_موديل_موديل_جلب_تري_ديبث": "treelite.model.Model.get_tree_depth",
    "تريليت_موديل_موديل_جلب_هيدير_اكسيسور": "treelite.model.Model.get_header_accessor",
    "تريليت_موديل_موديل_حمّل": "treelite.model.Model.load",
    "تريليت_موديل_موديل_ديسيرياليز": "treelite.model.Model.deserialize",
    "تريليت_موديل_موديل_ديسيرياليز_بايتات": "treelite.model.Model.deserialize_bytes",
    "تريليت_موديل_موديل_سيرياليز": "treelite.model.Model.serialize",
    "تريليت_موديل_موديل_سيرياليز_بايتات": "treelite.model.Model.serialize_bytes",
    "تريليت_موديل_موديل_فروم_كسجبوست": "treelite.model.Model.from_xgboost",
    "تريليت_موديل_موديل_فروم_كسجبوست_جسون": "treelite.model.Model.from_xgboost_json",
    "تريليت_موديل_موديل_فروم_ليغتجبم": "treelite.model.Model.from_lightgbm",
    "تريليت_موديل_موديل_فرّغ_اس_جسون": "treelite.model.Model.dump_as_json",
    "تريليت_موديل_موديل_كونكاتينات": "treelite.model.Model.concatenate",
    "تريليت_موديل_هيدير_اكسيسور": "treelite.model.HeaderAccessor",
    "تريليت_موديل_هيدير_اكسيسور_جلب_فيلد": "treelite.model.HeaderAccessor.get_field",
    "تريليت_موديل_هيدير_اكسيسور_ضبط_فيلد": "treelite.model.HeaderAccessor.set_field",
    "تريليت_وتيل_بايتات_فروم_نص_اند_حجم": "treelite.util.bytes_from_string_and_size",
    "تريليت_وتيل_بي_نص": "treelite.util.py_str",
    "تريليت_وتيل_تيبيستر_إلى_كتيبيس_نوع": "treelite.util.typestr_to_ctypes_type",
    "تريليت_وتيل_تيبيستر_إلى_نومبي_نوع": "treelite.util.typestr_to_numpy_type",
    "تريليت_وتيل_ك_اري": "treelite.util.c_array",
    "تريليت_وتيل_ك_نص": "treelite.util.c_str",
}

TREELITE_CONSTS = {
}

IMPORT_MODULES = ['treelite', 'treelite.core', 'treelite.frontend', 'treelite.gtil.gtil', 'treelite.libpath', 'treelite.model', 'treelite.model_builder', 'treelite.sklearn', 'treelite.sklearn.exporter', 'treelite.sklearn.importer', 'treelite.sklearn.isolation_forest', 'treelite.util']
IMPORT_CHECK = r"(?<![\w.])(?:treelite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TREELITE_HELP = [
    "# treelite - مكتبة treelite للغة APL",
]

_TREELITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _treelite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TREELITE_CONSTS:
        return TREELITE_CONSTS[word]
    if word in TREELITE_FUNCS:
        return TREELITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TREELITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TREELITE_TOKEN.sub(_treelite_replace, text)
