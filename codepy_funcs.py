"""مولّد تلقائياً — مكتبة codepy لـ APL.

مكتبة codepy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية codepy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CODEPY_FUNCS = {
    "كوديبي_بل_بوست_بيثون_مودول": "codepy.bpl.BoostPythonModule",
    "كوديبي_بل_بوست_بيثون_مودول_أضف_إلى_بريمبل": "codepy.bpl.BoostPythonModule.add_to_preamble",
    "كوديبي_بل_بوست_بيثون_مودول_أضف_إلى_مودول": "codepy.bpl.BoostPythonModule.add_to_module",
    "كوديبي_بل_بوست_بيثون_مودول_أضف_إلى_ينيت": "codepy.bpl.BoostPythonModule.add_to_init",
    "كوديبي_بل_بوست_بيثون_مودول_أضف_راو_فونكتيون": "codepy.bpl.BoostPythonModule.add_raw_function",
    "كوديبي_بل_بوست_بيثون_مودول_أضف_راو_فونكتيون_تضمين": "codepy.bpl.BoostPythonModule.add_raw_function_include",
    "كوديبي_بل_بوست_بيثون_مودول_أضف_ستروكت": "codepy.bpl.BoostPythonModule.add_struct",
    "كوديبي_بل_بوست_بيثون_مودول_أضف_فونكتيون": "codepy.bpl.BoostPythonModule.add_function",
    "كوديبي_بل_بوست_بيثون_مودول_أضف_كوديبي_تضمين": "codepy.bpl.BoostPythonModule.add_codepy_include",
    "كوديبي_بل_بوست_بيثون_مودول_جينيرات": "codepy.bpl.BoostPythonModule.generate",
    "كوديبي_بل_بوست_بيثون_مودول_كومبيل": "codepy.bpl.BoostPythonModule.compile",
    "كوديبي_بل_بوست_بيثون_مودول_يكسبوس_فيكتور_نوع": "codepy.bpl.BoostPythonModule.expose_vector_type",
    "كوديبي_تولتشين_GCC_تولتشين": "codepy.toolchain.GCCToolchain",
    "كوديبي_تولتشين_GCC_تولتشين_ابي_يد": "codepy.toolchain.GCCToolchain.abi_id",
    "كوديبي_تولتشين_GCC_تولتشين_جلب_فيرسيون_صف": "codepy.toolchain.GCCToolchain.get_version_tuple",
    "كوديبي_تولتشين_GCC_تولتشين_ويث_وبتيميزاتيون_ليفيل": "codepy.toolchain.GCCToolchain.with_optimization_level",
    "كوديبي_تولتشين_GCC_ليك_تولتشين": "codepy.toolchain.GCCLikeToolchain",
    "كوديبي_تولتشين_GCC_ليك_تولتشين_بويلد_وبجيكت": "codepy.toolchain.GCCLikeToolchain.build_object",
    "كوديبي_تولتشين_GCC_ليك_تولتشين_بويلد_يكستينسيون": "codepy.toolchain.GCCLikeToolchain.build_extension",
    "كوديبي_تولتشين_GCC_ليك_تولتشين_جلب_ديبيندينسيس": "codepy.toolchain.GCCLikeToolchain.get_dependencies",
    "كوديبي_تولتشين_GCC_ليك_تولتشين_جلب_فيرسيون": "codepy.toolchain.GCCLikeToolchain.get_version",
    "كوديبي_تولتشين_GCC_ليك_تولتشين_لينك_يكستينسيون": "codepy.toolchain.GCCLikeToolchain.link_extension",
    "كوديبي_تولتشين_GCC_ليك_تولتشين_ينابل_ديبوجينج": "codepy.toolchain.GCCLikeToolchain.enable_debugging",
    "كوديبي_تولتشين_NVCC_تولتشين": "codepy.toolchain.NVCCToolchain",
    "كوديبي_تولتشين_NVCC_تولتشين_ابي_يد": "codepy.toolchain.NVCCToolchain.abi_id",
    "كوديبي_تولتشين_NVCC_تولتشين_بويلد_وبجيكت": "codepy.toolchain.NVCCToolchain.build_object",
    "كوديبي_تولتشين_NVCC_تولتشين_جلب_فيرسيون_صف": "codepy.toolchain.NVCCToolchain.get_version_tuple",
    "كوديبي_تولتشين_NVCC_تولتشين_ويث_وبتيميزاتيون_ليفيل": "codepy.toolchain.NVCCToolchain.with_optimization_level",
    "كوديبي_تولتشين_استدعاء_كابتور_اوتبوت": "codepy.toolchain.call_capture_output",
    "كوديبي_تولتشين_تولتشين": "codepy.toolchain.Toolchain",
    "كوديبي_تولتشين_تولتشين_أضف_ليبراري": "codepy.toolchain.Toolchain.add_library",
    "كوديبي_تولتشين_تولتشين_ابي_يد": "codepy.toolchain.Toolchain.abi_id",
    "كوديبي_تولتشين_تولتشين_انسخ": "codepy.toolchain.Toolchain.copy",
    "كوديبي_تولتشين_تولتشين_بويلد_وبجيكت": "codepy.toolchain.Toolchain.build_object",
    "كوديبي_تولتشين_تولتشين_بويلد_يكستينسيون": "codepy.toolchain.Toolchain.build_extension",
    "كوديبي_تولتشين_تولتشين_جلب_ديبيندينسيس": "codepy.toolchain.Toolchain.get_dependencies",
    "كوديبي_تولتشين_تولتشين_جلب_فيرسيون": "codepy.toolchain.Toolchain.get_version",
    "كوديبي_تولتشين_تولتشين_جويس_خطأ": "codepy.toolchain.ToolchainGuessError",
    "كوديبي_تولتشين_تولتشين_لينك_يكستينسيون": "codepy.toolchain.Toolchain.link_extension",
    "كوديبي_تولتشين_تولتشين_ويث_وبتيميزاتيون_ليفيل": "codepy.toolchain.Toolchain.with_optimization_level",
    "كوديبي_تولتشين_جويس_تولتشين": "codepy.toolchain.guess_toolchain",
    "كوديبي_تولتشين_جويس_نفك_تولتشين": "codepy.toolchain.guess_nvcc_toolchain",
    "كوديبي_تولس_اربط_كونتينويد_أسطر": "codepy.tools.join_continued_lines",
    "كوديبي_تولس_حمّل_ديناميك": "codepy.tools.load_dynamic",
    "كوديبي_جيت_تيمب_دير_ماناجير": "codepy.jit.TempDirManager",
    "كوديبي_جيت_تيمب_دير_ماناجير_خطأ_كلين_وب": "codepy.jit.TempDirManager.error_clean_up",
    "كوديبي_جيت_تيمب_دير_ماناجير_سوب": "codepy.jit.TempDirManager.sub",
    "كوديبي_جيت_تيمب_دير_ماناجير_كلين_وب": "codepy.jit.TempDirManager.clean_up",
    "كوديبي_جيت_ذاكرة_مؤقتة_قفل_ماناجير": "codepy.jit.CacheLockManager",
    "كوديبي_جيت_ذاكرة_مؤقتة_قفل_ماناجير_خطأ_كلين_وب": "codepy.jit.CacheLockManager.error_clean_up",
    "كوديبي_جيت_ذاكرة_مؤقتة_قفل_ماناجير_كلين_وب": "codepy.jit.CacheLockManager.clean_up",
    "كوديبي_جيت_كلينوب_أساس": "codepy.jit.CleanupBase",
    "كوديبي_جيت_كلينوب_أساس_خطأ_كلين_وب": "codepy.jit.CleanupBase.error_clean_up",
    "كوديبي_جيت_كلينوب_أساس_كلين_وب": "codepy.jit.CleanupBase.clean_up",
    "كوديبي_جيت_كلينوب_ماناجير": "codepy.jit.CleanupManager",
    "كوديبي_جيت_كلينوب_ماناجير_خطأ_كلين_وب": "codepy.jit.CleanupManager.error_clean_up",
    "كوديبي_جيت_كلينوب_ماناجير_ريجيستير": "codepy.jit.CleanupManager.register",
    "كوديبي_جيت_كلينوب_ماناجير_كلين_وب": "codepy.jit.CleanupManager.clean_up",
    "كوديبي_جيت_كومبيل_فروم_نص": "codepy.jit.compile_from_string",
    "كوديبي_جيت_لينك_يكستينسيون": "codepy.jit.link_extension",
    "كوديبي_جيت_مودول_ذاكرة_مؤقتة_دير_ماناجير": "codepy.jit.ModuleCacheDirManager",
    "كوديبي_جيت_مودول_ذاكرة_مؤقتة_دير_ماناجير_خطأ_كلين_وب": "codepy.jit.ModuleCacheDirManager.error_clean_up",
    "كوديبي_جيت_مودول_ذاكرة_مؤقتة_دير_ماناجير_ريسيت": "codepy.jit.ModuleCacheDirManager.reset",
    "كوديبي_جيت_مودول_ذاكرة_مؤقتة_دير_ماناجير_سوب": "codepy.jit.ModuleCacheDirManager.sub",
    "كوديبي_جيت_مودول_ذاكرة_مؤقتة_دير_ماناجير_كلين_وب": "codepy.jit.ModuleCacheDirManager.clean_up",
    "كوديبي_جيت_يكستينسيون_فروم_نص": "codepy.jit.extension_from_string",
    "كوديبي_جيت_يكستينسيون_ملف_فروم_نص": "codepy.jit.extension_file_from_string",
    "كوديبي_كودا_كودا_مودول": "codepy.cuda.CudaModule",
    "كوديبي_كودا_كودا_مودول_أضف_إلى_بريمبل": "codepy.cuda.CudaModule.add_to_preamble",
    "كوديبي_كودا_كودا_مودول_أضف_إلى_مودول": "codepy.cuda.CudaModule.add_to_module",
    "كوديبي_كودا_كودا_مودول_أضف_فونكتيون": "codepy.cuda.CudaModule.add_function",
    "كوديبي_كودا_كودا_مودول_جينيرات": "codepy.cuda.CudaModule.generate",
    "كوديبي_كودا_كودا_مودول_كومبيل": "codepy.cuda.CudaModule.compile",
    "كوديبي_كومبيل_خطأ": "codepy.CompileError",
    "كوديبي_ليبراريس_أضف_بوست_بيثون": "codepy.libraries.add_boost_python",
    "كوديبي_ليبراريس_أضف_بوست_نوميريك_بيندينجس": "codepy.libraries.add_boost_numeric_bindings",
    "كوديبي_ليبراريس_أضف_بي_مودول": "codepy.libraries.add_py_module",
    "كوديبي_ليبراريس_أضف_بيبيند_11": "codepy.libraries.add_pybind11",
    "كوديبي_ليبراريس_أضف_بيوبلاس": "codepy.libraries.add_pyublas",
    "كوديبي_ليبراريس_أضف_كودا": "codepy.libraries.add_cuda",
    "كوديبي_ليبراريس_أضف_كوديبي": "codepy.libraries.add_codepy",
    "كوديبي_ليبراريس_أضف_نومبي": "codepy.libraries.add_numpy",
    "كوديبي_ليبراريس_أضف_هيدج": "codepy.libraries.add_hedge",
    "كوديبي_ليبراريس_جلب_اكسيتوب_إعداد": "codepy.libraries.get_aksetup_config",
    "كوديبي_ليبراريس_جلب_بوست_ليبنام": "codepy.libraries.get_boost_libname",
    "كوديبي_ليبراريس_جيتسترينج": "codepy.libraries.getstring",
    "كوديبي_ليبراريس_جيتليست": "codepy.libraries.getlist",
    "كوديبي_ليبراريس_سيرتش_عند_مسار": "codepy.libraries.search_on_path",
    "كوديبي_ليبراريس_يكسباند_خيارات": "codepy.libraries.expand_options",
    "كوديبي_ليبراريس_يكسباند_قيمة": "codepy.libraries.expand_value",
    "كوديبي_ليبراريس_يكسباند_نص": "codepy.libraries.expand_str",
    "كوديبي_يليمينتويس_ارجومينت": "codepy.elementwise.Argument",
    "كوديبي_يليمينتويس_ارجومينت_ارج_اسم": "codepy.elementwise.Argument.arg_name",
    "كوديبي_يليمينتويس_ارجومينت_ديكلاراتور": "codepy.elementwise.Argument.declarator",
    "كوديبي_يليمينتويس_جلب_يلويس_كيرنيل": "codepy.elementwise.get_elwise_kernel",
    "كوديبي_يليمينتويس_جلب_يلويس_مودول_بيناري": "codepy.elementwise.get_elwise_module_binary",
    "كوديبي_يليمينتويس_جلب_يلويس_مودول_ديسكريبتور": "codepy.elementwise.get_elwise_module_descriptor",
    "كوديبي_يليمينتويس_سكالار_ارج": "codepy.elementwise.ScalarArg",
    "كوديبي_يليمينتويس_سكالار_ارج_ارج_اسم": "codepy.elementwise.ScalarArg.arg_name",
    "كوديبي_يليمينتويس_سكالار_ارج_ديكلاراتور": "codepy.elementwise.ScalarArg.declarator",
    "كوديبي_يليمينتويس_فيكتور_ارج": "codepy.elementwise.VectorArg",
    "كوديبي_يليمينتويس_فيكتور_ارج_ارج_اسم": "codepy.elementwise.VectorArg.arg_name",
    "كوديبي_يليمينتويس_فيكتور_ارج_ديكلاراتور": "codepy.elementwise.VectorArg.declarator",
    "كوديبي_يليمينتويس_ماك_لينير_كومب_كيرنيل": "codepy.elementwise.make_linear_comb_kernel",
    "كوديبي_يليمينتويس_ماك_لينير_كومب_كيرنيل_ويث_نتيجة_دتيب": "codepy.elementwise.make_linear_comb_kernel_with_result_dtype",
    "كوديبي_يليمينتويس_يليمينتويس_كيرنيل": "codepy.elementwise.ElementwiseKernel",
}

CODEPY_CONSTS = {
}

IMPORT_MODULES = ['codepy', 'codepy.bpl', 'codepy.cuda', 'codepy.elementwise', 'codepy.jit', 'codepy.libraries', 'codepy.toolchain', 'codepy.tools']
IMPORT_CHECK = r"(?<![\w.])(?:codepy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CODEPY_HELP = [
    "# codepy - مكتبة codepy للغة APL",
]

_CODEPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _codepy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CODEPY_CONSTS:
        return CODEPY_CONSTS[word]
    if word in CODEPY_FUNCS:
        return CODEPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CODEPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CODEPY_TOKEN.sub(_codepy_replace, text)
