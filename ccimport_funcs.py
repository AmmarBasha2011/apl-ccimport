"""مولّد تلقائياً — مكتبة ccimport لـ APL.

مكتبة ccimport للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ccimport، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CCIMPORT_FUNCS = {
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير": "ccimport.buildtools.writer.BaseWritter",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_أضف_تارجيت": "ccimport.buildtools.writer.BaseWritter.add_target",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_أضف_شاريد_تارجيت": "ccimport.buildtools.writer.BaseWritter.add_shared_target",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_إنشاء_بتش_رول": "ccimport.buildtools.writer.BaseWritter.create_pch_rule",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_إنشاء_بويلد_رول": "ccimport.buildtools.writer.BaseWritter.create_build_rule",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_إنشاء_لينكير_رول": "ccimport.buildtools.writer.BaseWritter.create_linker_rule",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_جك_بويلد_سيتوب": "ccimport.buildtools.writer.BaseWritter.gcc_build_setup",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_جك_لينك_سيتوب": "ccimport.buildtools.writer.BaseWritter.gcc_link_setup",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_جلب_مابيد_ك_لد": "ccimport.buildtools.writer.BaseWritter.get_mapped_cc_ld",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_مسفك_بويلد_سيتوب": "ccimport.buildtools.writer.BaseWritter.msvc_build_setup",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_مسفك_لينك_سيتوب": "ccimport.buildtools.writer.BaseWritter.msvc_link_setup",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_نفك_بويلد_سيتوب": "ccimport.buildtools.writer.BaseWritter.nvcc_build_setup",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_نفك_لينك_سيتوب": "ccimport.buildtools.writer.BaseWritter.nvcc_link_setup",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_يمك_بويلد_سيتوب": "ccimport.buildtools.writer.BaseWritter.emcc_build_setup",
    "كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_يمك_لينك_سيتوب": "ccimport.buildtools.writer.BaseWritter.emcc_link_setup",
    "كسيمبورت_بويلدتولس_وريتير_إنشاء_سيمبل_نينجا": "ccimport.buildtools.writer.create_simple_ninja",
    "كسيمبورت_بويلدتولس_وريتير_افتراضي_بويلد_ميتا": "ccimport.buildtools.writer.default_build_meta",
    "كسيمبورت_بويلدتولس_وريتير_بويلد_سيمبل_نينجا": "ccimport.buildtools.writer.build_simple_ninja",
    "كسيمبورت_بويلدتولس_وريتير_جمّع_قاموس_حسب_قسّم": "ccimport.buildtools.writer.group_dict_by_split",
    "كسيمبورت_بويلدتولس_وريتير_شغّل_سيمبل_نينجا": "ccimport.buildtools.writer.run_simple_ninja",
    "كسيمبورت_بويلدتولس_وريتير_فريد_اسم_بول": "ccimport.buildtools.writer.UniqueNamePool",
    "كسيمبورت_بويلدتولس_وريتير_فيل_بويلد_أعلام": "ccimport.buildtools.writer.fill_build_flags",
    "كسيمبورت_بويلدتولس_وريتير_فيل_لينك_أعلام": "ccimport.buildtools.writer.fill_link_flags",
    "كسيمبورت_بويلدميتا_C_أعلام_نود": "ccimport.buildmeta.CFlagsNode",
    "كسيمبورت_بويلدميتا_C_أعلام_نود_انسخ": "ccimport.buildmeta.CFlagsNode.copy",
    "كسيمبورت_بويلدميتا_بويلد_ميتا": "ccimport.buildmeta.BuildMeta",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_بريفات_كفلاجس": "ccimport.buildmeta.BuildMeta.add_private_cflags",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_بريفات_ينكلوديس": "ccimport.buildmeta.BuildMeta.add_private_includes",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_بوبليك_كفلاجس": "ccimport.buildmeta.BuildMeta.add_public_cflags",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_بوبليك_ينكلوديس": "ccimport.buildmeta.BuildMeta.add_public_includes",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_جلوبال_كفلاجس": "ccimport.buildmeta.BuildMeta.add_global_cflags",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_جلوبال_ينكلوديس": "ccimport.buildmeta.BuildMeta.add_global_includes",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_كفلاجس": "ccimport.buildmeta.BuildMeta.add_cflags",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_لدفلاجس": "ccimport.buildmeta.BuildMeta.add_ldflags",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_ليبراري_باثس": "ccimport.buildmeta.BuildMeta.add_library_paths",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_ليبراريس": "ccimport.buildmeta.BuildMeta.add_libraries",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_ينكلوديس": "ccimport.buildmeta.BuildMeta.add_includes",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_انسخ": "ccimport.buildmeta.BuildMeta.copy",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_جلب_جلوبال_كفلاجس": "ccimport.buildmeta.BuildMeta.get_global_cflags",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_جلب_جلوبال_ينكلوديس": "ccimport.buildmeta.BuildMeta.get_global_includes",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_جلب_كل_كفلاجس": "ccimport.buildmeta.BuildMeta.get_all_cflags",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_جلب_لوكال_كفلاجس": "ccimport.buildmeta.BuildMeta.get_local_cflags",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_جلب_لوكال_ينكلوديس": "ccimport.buildmeta.BuildMeta.get_local_includes",
    "كسيمبورت_بويلدميتا_بويلد_ميتا_ينهيريت": "ccimport.buildmeta.BuildMeta.inherit",
    "كسيمبورت_بويلدميتا_جمّع_قاموس_حسب_قسّم": "ccimport.buildmeta.group_dict_by_split",
    "كسيمبورت_بويلدميتا_ينكلوديس_نود": "ccimport.buildmeta.IncludesNode",
    "كسيمبورت_بويلدميتا_ينكلوديس_نود_انسخ": "ccimport.buildmeta.IncludesNode.copy",
    "كسيمبورت_جلوبال_كفج_جلوبال_إعداد": "ccimport.global_cfg.GlobalConfig",
    "كسيمبورت_ساورك_تكرار_توكين_نوع": "ccimport.source_iter.TokenType",
    "كسيمبورت_ساورك_تكرار_جد_قائمة_نص_بريفيكس": "ccimport.source_iter.find_list_str_prefix",
    "كسيمبورت_ساورك_تكرار_فونكتيون_ديف": "ccimport.source_iter.FunctionDef",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر": "ccimport.source_iter.CppSourceIterator",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_التالي_براكيت": "ccimport.source_iter.CppSourceIterator.next_bracket",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_التالي_راوند": "ccimport.source_iter.CppSourceIterator.next_round",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_التالي_سيميكولون": "ccimport.source_iter.CppSourceIterator.next_semicolon",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_التالي_كورلي": "ccimport.source_iter.CppSourceIterator.next_curly",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_التالي_يدينتيفير": "ccimport.source_iter.CppSourceIterator.next_identifier",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جد_سيمبولس_ين_مدى": "ccimport.source_iter.CppSourceIterator.find_symbols_in_range",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جد_فونكتيون_بريفيكس": "ccimport.source_iter.CppSourceIterator.find_function_prefix",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جد_كل_كلاس_ديف": "ccimport.source_iter.CppSourceIterator.find_all_class_def",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جد_ماركيد_يدينتيفير": "ccimport.source_iter.CppSourceIterator.find_marked_identifier",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جد_يدينتيفير_بريفيكس": "ccimport.source_iter.CppSourceIterator.find_identifier_prefix",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جد_يدينتيفير_مدى": "ccimport.source_iter.CppSourceIterator.find_identifier_range",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جلب_سيمبول_بوسيس": "ccimport.source_iter.CppSourceIterator.get_symbol_poses",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جلب_ناميسباك_رانجيس": "ccimport.source_iter.CppSourceIterator.get_namespace_ranges",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_حالة": "ccimport.source_iter.CppSourceIterator.state",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_ريستور_حالة": "ccimport.source_iter.CppSourceIterator.restore_state",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_ريسيت_براكيت_عدد": "ccimport.source_iter.CppSourceIterator.reset_bracket_count",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_سكيب_نص_كومينت": "ccimport.source_iter.CppSourceIterator.skip_string_comment",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_سكيب_يدينتيفير": "ccimport.source_iter.CppSourceIterator.skip_identifier",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_موف": "ccimport.source_iter.CppSourceIterator.move",
    "كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_ينك_براكيت": "ccimport.source_iter.CppSourceIterator.inc_bracket",
    "كسيمبورت_ساورك_تكرار_كب_سيمبل_توكينيز": "ccimport.source_iter.cpp_simple_tokenize",
    "كسيمبورت_ساورك_تكرار_كلاس_ديف": "ccimport.source_iter.ClassDef",
    "كسيمبورت_ساورك_تكرار_يدينتيفير_ميتا": "ccimport.source_iter.IdentifierMeta",
    "كسيمبورت_كور_جلب_فول_ملف_اسم": "ccimport.core.get_full_file_name",
    "كسيمبورت_كور_كسيمبورت": "ccimport.core.ccimport",
    "كسيمبورت_كومبات_OS_نوع": "ccimport.compat.OSType",
    "كسيمبورت_كومبات_جلب_بيبيند_11_ينكلوديس": "ccimport.compat.get_pybind11_includes",
    "كسيمبورت_كومبات_جلب_بيثون_فيرسيون": "ccimport.compat.get_python_version",
    "كسيمبورت_كومبات_جلب_بيثون_ينكلوديس": "ccimport.compat.get_python_includes",
    "كسيمبورت_كومبات_جلب_سيستيم_تضمين_باثس": "ccimport.compat.get_system_include_paths",
    "كسيمبورت_كومبات_جلب_وس_اسم": "ccimport.compat.get_os_name",
    "كسيمبورت_كومبات_جلب_يكستينسيون_سوفيكس": "ccimport.compat.get_extension_suffix",
    "كسيمبورت_كومبات_جلب_يكستينسيون_سوفيكس_لينوكس_كوستوم": "ccimport.compat.get_extension_suffix_linux_custom",
    "كسيمبورت_كومبات_لوكات_ليبيثون_2": "ccimport.compat.locate_libpython_2",
    "كسيمبورت_كونستانتس_جلب_كومبيلير_طبّق": "ccimport.constants.get_compiler_map",
    "كسيمبورت_لودير_تري_كابتور_يمبورت_أجزاء": "ccimport.loader.try_capture_import_parts",
    "كسيمبورت_لودير_تري_يمبورت_فروم_مسار": "ccimport.loader.try_import_from_path",
    "كسيمبورت_لودير_لوكات_باكاج": "ccimport.loader.locate_package",
    "كسيمبورت_لودير_لوكات_توب_باكاج": "ccimport.loader.locate_top_package",
    "كسيمبورت_وتيلس_تيمبدير": "ccimport.utils.tempdir",
    "كسيمبورت_وتيلس_هاشابل_ريجيستري": "ccimport.utils.HashableRegistry",
    "كسيمبورت_وتيلس_هاشابل_ريجيستري_ريجيستير": "ccimport.utils.HashableRegistry.register",
    "كسيمبورت_يكستينسيون_CC_يمبورت_بويلد": "ccimport.extension.CCImportBuild",
    "كسيمبورت_يكستينسيون_CC_يمبورت_بويلد_بويلد_يكستينسيون": "ccimport.extension.CCImportBuild.build_extension",
    "كسيمبورت_يكستينسيون_CC_يمبورت_بويلد_شغّل": "ccimport.extension.CCImportBuild.run",
    "كسيمبورت_يكستينسيون_CC_يمبورت_يكستينسيون": "ccimport.extension.CCImportExtension",
    "كسيمبورت_يكستينسيون_يكست_رد_نداء": "ccimport.extension.ExtCallback",
}

CCIMPORT_CONSTS = {
    "كسيمبورت_بويلدتولس_وريتير_افتراضي_MSVC_DEP_بريفيكس": "ccimport.buildtools.writer.DEFAULT_MSVC_DEP_PREFIX",
    "كسيمبورت_ساورك_تكرار_CPP_سيمبل_TOKEN": "ccimport.source_iter.CPP_SIMPLE_TOKEN",
    "كسيمبورت_كور_افتراضي_MSVC_DEP_بريفيكس": "ccimport.core.DEFAULT_MSVC_DEP_PREFIX",
}

IMPORT_MODULES = ['ccimport', 'ccimport.buildmeta', 'ccimport.buildtools.writer', 'ccimport.compat', 'ccimport.constants', 'ccimport.core', 'ccimport.extension', 'ccimport.global_cfg', 'ccimport.loader', 'ccimport.source_iter', 'ccimport.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ccimport)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CCIMPORT_HELP = [
    "# ccimport - مكتبة ccimport للغة APL",
]

_CCIMPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ccimport_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CCIMPORT_CONSTS:
        return CCIMPORT_CONSTS[word]
    if word in CCIMPORT_FUNCS:
        return CCIMPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CCIMPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CCIMPORT_TOKEN.sub(_ccimport_replace, text)
