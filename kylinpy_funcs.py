"""مولّد تلقائياً — مكتبة kylinpy لـ APL.

مكتبة kylinpy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kylinpy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KYLINPY_FUNCS = {
    "كيلينبي_داتاساورك_كوب_ساورك_كوب_ساورك": "kylinpy.datasource.cube_source.CubeSource",
    "كيلينبي_داتاساورك_هيف_ساورك_هيف_ساورك": "kylinpy.datasource.hive_source.HiveSource",
    "كيلينبي_سقلا_دياليكت_كيلين_SQL_كومبيلير": "kylinpy.sqla_dialect.KylinSQLCompiler",
    "كيلينبي_سقلا_دياليكت_كيلين_SQL_كومبيلير_فيسيت_كولومن": "kylinpy.sqla_dialect.KylinSQLCompiler.visit_column",
    "كيلينبي_سقلا_دياليكت_كيلين_SQL_كومبيلير_فيسيت_لابيل": "kylinpy.sqla_dialect.KylinSQLCompiler.visit_label",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت": "kylinpy.sqla_dialect.KylinDialect",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_إنشاء_كونيكت_ارجس": "kylinpy.sqla_dialect.KylinDialect.create_connect_args",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_بك_كونسترينت": "kylinpy.sqla_dialect.KylinDialect.get_pk_constraint",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_تابل_ناميس": "kylinpy.sqla_dialect.KylinDialect.get_table_names",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_ستشيما_ناميس": "kylinpy.sqla_dialect.KylinDialect.get_schema_names",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_عرض_ناميس": "kylinpy.sqla_dialect.KylinDialect.get_view_names",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_فريد_كونسترينتس": "kylinpy.sqla_dialect.KylinDialect.get_unique_constraints",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_فوريجن_مفاتيح": "kylinpy.sqla_dialect.KylinDialect.get_foreign_keys",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_كولومنس": "kylinpy.sqla_dialect.KylinDialect.get_columns",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_ينديكسيس": "kylinpy.sqla_dialect.KylinDialect.get_indexes",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_دبابي": "kylinpy.sqla_dialect.KylinDialect.dbapi",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_دو_يكسيكوت": "kylinpy.sqla_dialect.KylinDialect.do_execute",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_يملك_تابل": "kylinpy.sqla_dialect.KylinDialect.has_table",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_يملك_تسلسل": "kylinpy.sqla_dialect.KylinDialect.has_sequence",
    "كيلينبي_سقلا_دياليكت_كيلين_دياليكت_ينيتياليز": "kylinpy.sqla_dialect.KylinDialect.initialize",
    "كيلينبي_سقلا_دياليكت_كيلين_يدينتيفير_بريبارير": "kylinpy.sqla_dialect.KylinIdentifierPreparer",
    "كيلينبي_سقلا_دياليكت_كيلين_يدينتيفير_بريبارير_فورمات_لابيل": "kylinpy.sqla_dialect.KylinIdentifierPreparer.format_label",
    "كيلينبي_كلينت_كلينت_ريسبونس": "kylinpy.client.client.Response",
    "كيلينبي_كلينت_كلينت_كلينت": "kylinpy.client.client.Client",
    "كيلينبي_كلينت_يكسيبتيونس_HTTP_خطأ": "kylinpy.client.exceptions.HTTPError",
    "كيلينبي_كلينت_يكسيبتيونس_باد_ريكويستس_خطأ": "kylinpy.client.exceptions.BadRequestsError",
    "كيلينبي_كلينت_يكسيبتيونس_بيلود_تو_لارج_خطأ": "kylinpy.client.exceptions.PayloadTooLargeError",
    "كيلينبي_كلينت_يكسيبتيونس_تو_كثير_ريكويستس_خطأ": "kylinpy.client.exceptions.TooManyRequestsError",
    "كيلينبي_كلينت_يكسيبتيونس_جاتيوي_مهلة_خطأ": "kylinpy.client.exceptions.GatewayTimeoutError",
    "كيلينبي_كلينت_يكسيبتيونس_سيرفيك_ونافيلابل_خطأ": "kylinpy.client.exceptions.ServiceUnavailableError",
    "كيلينبي_كلينت_يكسيبتيونس_فوربيدين_خطأ": "kylinpy.client.exceptions.ForbiddenError",
    "كيلينبي_كلينت_يكسيبتيونس_ميثود_نوت_الويد_خطأ": "kylinpy.client.exceptions.MethodNotAllowedError",
    "كيلينبي_كلينت_يكسيبتيونس_نوت_فاوند_خطأ": "kylinpy.client.exceptions.NotFoundError",
    "كيلينبي_كلينت_يكسيبتيونس_هاندل_خطأ": "kylinpy.client.exceptions.handle_error",
    "كيلينبي_كلينت_يكسيبتيونس_وناوثوريزيد_خطأ": "kylinpy.client.exceptions.UnauthorizedError",
    "كيلينبي_كلينت_يكسيبتيونس_ونسوبورتيد_ميديا_نوع_خطأ": "kylinpy.client.exceptions.UnsupportedMediaTypeError",
    "كيلينبي_كلينت_يكسيبتيونس_ينتيرنال_سيرفير_خطأ": "kylinpy.client.exceptions.InternalServerError",
    "كيلينبي_كيلينبي_بروجيكت": "kylinpy.kylinpy.Project",
    "كيلينبي_كيلينبي_بروجيكت_جلب_داتاساورك": "kylinpy.kylinpy.Project.get_datasource",
    "كيلينبي_كيلينبي_بروجيكت_جلب_ساورك_تابليس": "kylinpy.kylinpy.Project.get_source_tables",
    "كيلينبي_كيلينبي_بروجيكت_كويري": "kylinpy.kylinpy.Project.query",
    "كيلينبي_كيلينبي_دسن_بروكسي": "kylinpy.kylinpy.dsn_proxy",
    "كيلينبي_كيلينبي_كيلين_كلينت": "kylinpy.kylinpy.KylinClient",
    "كيلينبي_كيلينبي_كيلين_كلينت_باسيك_اوث": "kylinpy.kylinpy.KylinClient.basic_auth",
    "كيلينبي_كيلينبي_كيلين_كلينت_ضبط_ف_2_ابي": "kylinpy.kylinpy.KylinClient.set_v2_api",
    "كيلينبي_كيليندب_كورسور": "kylinpy.kylindb.Cursor",
    "كيلينبي_كيليندب_كورسور_أغلق": "kylinpy.kylindb.Cursor.close",
    "كيلينبي_كيليندب_كورسور_سيتاوتبوتسيز": "kylinpy.kylindb.Cursor.setoutputsize",
    "كيلينبي_كيليندب_كورسور_سيتينبوتسيزيس": "kylinpy.kylindb.Cursor.setinputsizes",
    "كيلينبي_كيليندب_كورسور_فيتشال": "kylinpy.kylindb.Cursor.fetchall",
    "كيلينبي_كيليندب_كورسور_فيتشماني": "kylinpy.kylindb.Cursor.fetchmany",
    "كيلينبي_كيليندب_كورسور_فيتشون": "kylinpy.kylindb.Cursor.fetchone",
    "كيلينبي_كيليندب_كورسور_كالبروك": "kylinpy.kylindb.Cursor.callproc",
    "كيلينبي_كيليندب_كورسور_نيكستسيت": "kylinpy.kylindb.Cursor.nextset",
    "كيلينبي_كيليندب_كورسور_يكسيكوت": "kylinpy.kylindb.Cursor.execute",
    "كيلينبي_كيليندب_كورسور_يكسيكوتيماني": "kylinpy.kylindb.Cursor.executemany",
    "كيلينبي_كيليندب_كيلين_DB": "kylinpy.kylindb.KylinDB",
    "كيلينبي_كيليندب_كيلين_DB_أغلق": "kylinpy.kylindb.KylinDB.close",
    "كيلينبي_كيليندب_كيلين_DB_رولباك": "kylinpy.kylindb.KylinDB.rollback",
    "كيلينبي_كيليندب_كيلين_DB_كورسور": "kylinpy.kylindb.KylinDB.cursor",
    "كيلينبي_كيليندب_كيلين_DB_كوميت": "kylinpy.kylindb.KylinDB.commit",
    "كيلينبي_كيليندب_كيلين_DB_كونيكت": "kylinpy.kylindb.KylinDB.connect",
    "كيلينبي_وتيلس_سقلا_أنواع_كيلين_إلى_سقلا": "kylinpy.utils.sqla_types.kylin_to_sqla",
    "كيلينبي_وتيلس_كومبات_اس_ونيكود": "kylinpy.utils.compat.as_unicode",
    "كيلينبي_وتيلس_كيلين_أنواع_كيلين_إلى_بيثون": "kylinpy.utils.kylin_types.kylin_to_python",
}

KYLINPY_CONSTS = {
    "كيلينبي_وتيلس_كومبات_PY3": "kylinpy.utils.compat.PY3",
}

IMPORT_MODULES = ['kylinpy', 'kylinpy.client.client', 'kylinpy.client.exceptions', 'kylinpy.datasource.cube_source', 'kylinpy.datasource.hive_source', 'kylinpy.kylindb', 'kylinpy.kylinpy', 'kylinpy.sqla_dialect', 'kylinpy.utils.compat', 'kylinpy.utils.kylin_types', 'kylinpy.utils.sqla_types']
IMPORT_CHECK = r"(?<![\w.])(?:kylinpy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KYLINPY_HELP = [
    "# kylinpy - مكتبة kylinpy للغة APL",
]

_KYLINPY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kylinpy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KYLINPY_CONSTS:
        return KYLINPY_CONSTS[word]
    if word in KYLINPY_FUNCS:
        return KYLINPY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KYLINPY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KYLINPY_TOKEN.sub(_kylinpy_replace, text)
