Last updated: 2026-12-07

# مكتبة ccimport للغة APL

مكتبة ccimport للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ccimport`.

## التثبيت

```
عمار مكتبة تحميل ccimport
```

أو من داخل مشروعك:

```apl
استورد ccimport
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ccimport`، فلازم تكون متسطبة:

```
pip install ccimport
```

## الكلمات اللي بتضيفها

**102 عنصراً عربياً** (الدوال: 99، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير` | `ccimport.buildtools.writer.BaseWritter` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_أضف_تارجيت` | `ccimport.buildtools.writer.BaseWritter.add_target` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_أضف_شاريد_تارجيت` | `ccimport.buildtools.writer.BaseWritter.add_shared_target` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_إنشاء_بتش_رول` | `ccimport.buildtools.writer.BaseWritter.create_pch_rule` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_إنشاء_بويلد_رول` | `ccimport.buildtools.writer.BaseWritter.create_build_rule` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_إنشاء_لينكير_رول` | `ccimport.buildtools.writer.BaseWritter.create_linker_rule` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_جك_بويلد_سيتوب` | `ccimport.buildtools.writer.BaseWritter.gcc_build_setup` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_جك_لينك_سيتوب` | `ccimport.buildtools.writer.BaseWritter.gcc_link_setup` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_جلب_مابيد_ك_لد` | `ccimport.buildtools.writer.BaseWritter.get_mapped_cc_ld` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_مسفك_بويلد_سيتوب` | `ccimport.buildtools.writer.BaseWritter.msvc_build_setup` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_مسفك_لينك_سيتوب` | `ccimport.buildtools.writer.BaseWritter.msvc_link_setup` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_نفك_بويلد_سيتوب` | `ccimport.buildtools.writer.BaseWritter.nvcc_build_setup` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_نفك_لينك_سيتوب` | `ccimport.buildtools.writer.BaseWritter.nvcc_link_setup` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_يمك_بويلد_سيتوب` | `ccimport.buildtools.writer.BaseWritter.emcc_build_setup` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_أساس_وريتير_يمك_لينك_سيتوب` | `ccimport.buildtools.writer.BaseWritter.emcc_link_setup` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_إنشاء_سيمبل_نينجا` | `ccimport.buildtools.writer.create_simple_ninja` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_افتراضي_بويلد_ميتا` | `ccimport.buildtools.writer.default_build_meta` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_بويلد_سيمبل_نينجا` | `ccimport.buildtools.writer.build_simple_ninja` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_جمّع_قاموس_حسب_قسّم` | `ccimport.buildtools.writer.group_dict_by_split` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_شغّل_سيمبل_نينجا` | `ccimport.buildtools.writer.run_simple_ninja` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_فريد_اسم_بول` | `ccimport.buildtools.writer.UniqueNamePool` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_فيل_بويلد_أعلام` | `ccimport.buildtools.writer.fill_build_flags` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_فيل_لينك_أعلام` | `ccimport.buildtools.writer.fill_link_flags` | دالة |
| `كسيمبورت_بويلدميتا_C_أعلام_نود` | `ccimport.buildmeta.CFlagsNode` | دالة |
| `كسيمبورت_بويلدميتا_C_أعلام_نود_انسخ` | `ccimport.buildmeta.CFlagsNode.copy` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا` | `ccimport.buildmeta.BuildMeta` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_بريفات_كفلاجس` | `ccimport.buildmeta.BuildMeta.add_private_cflags` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_بريفات_ينكلوديس` | `ccimport.buildmeta.BuildMeta.add_private_includes` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_بوبليك_كفلاجس` | `ccimport.buildmeta.BuildMeta.add_public_cflags` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_بوبليك_ينكلوديس` | `ccimport.buildmeta.BuildMeta.add_public_includes` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_جلوبال_كفلاجس` | `ccimport.buildmeta.BuildMeta.add_global_cflags` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_جلوبال_ينكلوديس` | `ccimport.buildmeta.BuildMeta.add_global_includes` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_كفلاجس` | `ccimport.buildmeta.BuildMeta.add_cflags` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_لدفلاجس` | `ccimport.buildmeta.BuildMeta.add_ldflags` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_ليبراري_باثس` | `ccimport.buildmeta.BuildMeta.add_library_paths` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_ليبراريس` | `ccimport.buildmeta.BuildMeta.add_libraries` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_أضف_ينكلوديس` | `ccimport.buildmeta.BuildMeta.add_includes` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_انسخ` | `ccimport.buildmeta.BuildMeta.copy` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_جلب_جلوبال_كفلاجس` | `ccimport.buildmeta.BuildMeta.get_global_cflags` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_جلب_جلوبال_ينكلوديس` | `ccimport.buildmeta.BuildMeta.get_global_includes` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_جلب_كل_كفلاجس` | `ccimport.buildmeta.BuildMeta.get_all_cflags` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_جلب_لوكال_كفلاجس` | `ccimport.buildmeta.BuildMeta.get_local_cflags` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_جلب_لوكال_ينكلوديس` | `ccimport.buildmeta.BuildMeta.get_local_includes` | دالة |
| `كسيمبورت_بويلدميتا_بويلد_ميتا_ينهيريت` | `ccimport.buildmeta.BuildMeta.inherit` | دالة |
| `كسيمبورت_بويلدميتا_جمّع_قاموس_حسب_قسّم` | `ccimport.buildmeta.group_dict_by_split` | دالة |
| `كسيمبورت_بويلدميتا_ينكلوديس_نود` | `ccimport.buildmeta.IncludesNode` | دالة |
| `كسيمبورت_بويلدميتا_ينكلوديس_نود_انسخ` | `ccimport.buildmeta.IncludesNode.copy` | دالة |
| `كسيمبورت_جلوبال_كفج_جلوبال_إعداد` | `ccimport.global_cfg.GlobalConfig` | دالة |
| `كسيمبورت_ساورك_تكرار_توكين_نوع` | `ccimport.source_iter.TokenType` | دالة |
| `كسيمبورت_ساورك_تكرار_جد_قائمة_نص_بريفيكس` | `ccimport.source_iter.find_list_str_prefix` | دالة |
| `كسيمبورت_ساورك_تكرار_فونكتيون_ديف` | `ccimport.source_iter.FunctionDef` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر` | `ccimport.source_iter.CppSourceIterator` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_التالي_براكيت` | `ccimport.source_iter.CppSourceIterator.next_bracket` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_التالي_راوند` | `ccimport.source_iter.CppSourceIterator.next_round` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_التالي_سيميكولون` | `ccimport.source_iter.CppSourceIterator.next_semicolon` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_التالي_كورلي` | `ccimport.source_iter.CppSourceIterator.next_curly` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_التالي_يدينتيفير` | `ccimport.source_iter.CppSourceIterator.next_identifier` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جد_سيمبولس_ين_مدى` | `ccimport.source_iter.CppSourceIterator.find_symbols_in_range` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جد_فونكتيون_بريفيكس` | `ccimport.source_iter.CppSourceIterator.find_function_prefix` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جد_كل_كلاس_ديف` | `ccimport.source_iter.CppSourceIterator.find_all_class_def` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جد_ماركيد_يدينتيفير` | `ccimport.source_iter.CppSourceIterator.find_marked_identifier` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جد_يدينتيفير_بريفيكس` | `ccimport.source_iter.CppSourceIterator.find_identifier_prefix` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جد_يدينتيفير_مدى` | `ccimport.source_iter.CppSourceIterator.find_identifier_range` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جلب_سيمبول_بوسيس` | `ccimport.source_iter.CppSourceIterator.get_symbol_poses` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_جلب_ناميسباك_رانجيس` | `ccimport.source_iter.CppSourceIterator.get_namespace_ranges` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_حالة` | `ccimport.source_iter.CppSourceIterator.state` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_ريستور_حالة` | `ccimport.source_iter.CppSourceIterator.restore_state` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_ريسيت_براكيت_عدد` | `ccimport.source_iter.CppSourceIterator.reset_bracket_count` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_سكيب_نص_كومينت` | `ccimport.source_iter.CppSourceIterator.skip_string_comment` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_سكيب_يدينتيفير` | `ccimport.source_iter.CppSourceIterator.skip_identifier` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_موف` | `ccimport.source_iter.CppSourceIterator.move` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_ساورك_مكرر_ينك_براكيت` | `ccimport.source_iter.CppSourceIterator.inc_bracket` | دالة |
| `كسيمبورت_ساورك_تكرار_كب_سيمبل_توكينيز` | `ccimport.source_iter.cpp_simple_tokenize` | دالة |
| `كسيمبورت_ساورك_تكرار_كلاس_ديف` | `ccimport.source_iter.ClassDef` | دالة |
| `كسيمبورت_ساورك_تكرار_يدينتيفير_ميتا` | `ccimport.source_iter.IdentifierMeta` | دالة |
| `كسيمبورت_كور_جلب_فول_ملف_اسم` | `ccimport.core.get_full_file_name` | دالة |
| `كسيمبورت_كور_كسيمبورت` | `ccimport.core.ccimport` | دالة |
| `كسيمبورت_كومبات_OS_نوع` | `ccimport.compat.OSType` | دالة |
| `كسيمبورت_كومبات_جلب_بيبيند_11_ينكلوديس` | `ccimport.compat.get_pybind11_includes` | دالة |
| `كسيمبورت_كومبات_جلب_بيثون_فيرسيون` | `ccimport.compat.get_python_version` | دالة |
| `كسيمبورت_كومبات_جلب_بيثون_ينكلوديس` | `ccimport.compat.get_python_includes` | دالة |
| `كسيمبورت_كومبات_جلب_سيستيم_تضمين_باثس` | `ccimport.compat.get_system_include_paths` | دالة |
| `كسيمبورت_كومبات_جلب_وس_اسم` | `ccimport.compat.get_os_name` | دالة |
| `كسيمبورت_كومبات_جلب_يكستينسيون_سوفيكس` | `ccimport.compat.get_extension_suffix` | دالة |
| `كسيمبورت_كومبات_جلب_يكستينسيون_سوفيكس_لينوكس_كوستوم` | `ccimport.compat.get_extension_suffix_linux_custom` | دالة |
| `كسيمبورت_كومبات_لوكات_ليبيثون_2` | `ccimport.compat.locate_libpython_2` | دالة |
| `كسيمبورت_كونستانتس_جلب_كومبيلير_طبّق` | `ccimport.constants.get_compiler_map` | دالة |
| `كسيمبورت_لودير_تري_كابتور_يمبورت_أجزاء` | `ccimport.loader.try_capture_import_parts` | دالة |
| `كسيمبورت_لودير_تري_يمبورت_فروم_مسار` | `ccimport.loader.try_import_from_path` | دالة |
| `كسيمبورت_لودير_لوكات_باكاج` | `ccimport.loader.locate_package` | دالة |
| `كسيمبورت_لودير_لوكات_توب_باكاج` | `ccimport.loader.locate_top_package` | دالة |
| `كسيمبورت_وتيلس_تيمبدير` | `ccimport.utils.tempdir` | دالة |
| `كسيمبورت_وتيلس_هاشابل_ريجيستري` | `ccimport.utils.HashableRegistry` | دالة |
| `كسيمبورت_وتيلس_هاشابل_ريجيستري_ريجيستير` | `ccimport.utils.HashableRegistry.register` | دالة |
| `كسيمبورت_يكستينسيون_CC_يمبورت_بويلد` | `ccimport.extension.CCImportBuild` | دالة |
| `كسيمبورت_يكستينسيون_CC_يمبورت_بويلد_بويلد_يكستينسيون` | `ccimport.extension.CCImportBuild.build_extension` | دالة |
| `كسيمبورت_يكستينسيون_CC_يمبورت_بويلد_شغّل` | `ccimport.extension.CCImportBuild.run` | دالة |
| `كسيمبورت_يكستينسيون_CC_يمبورت_يكستينسيون` | `ccimport.extension.CCImportExtension` | دالة |
| `كسيمبورت_يكستينسيون_يكست_رد_نداء` | `ccimport.extension.ExtCallback` | دالة |
| `كسيمبورت_بويلدتولس_وريتير_افتراضي_MSVC_DEP_بريفيكس` | `ccimport.buildtools.writer.DEFAULT_MSVC_DEP_PREFIX` | ثابت |
| `كسيمبورت_ساورك_تكرار_CPP_سيمبل_TOKEN` | `ccimport.source_iter.CPP_SIMPLE_TOKEN` | ثابت |
| `كسيمبورت_كور_افتراضي_MSVC_DEP_بريفيكس` | `ccimport.core.DEFAULT_MSVC_DEP_PREFIX` | ثابت |
