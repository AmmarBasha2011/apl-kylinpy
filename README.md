# مكتبة kylinpy للغة APL

مكتبة kylinpy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kylinpy`.

## التثبيت

```
عمار مكتبة تحميل kylinpy
```

أو من داخل مشروعك:

```apl
استورد kylinpy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kylinpy`، فلازم تكون متسطبة:

```
pip install kylinpy
```

## الكلمات اللي بتضيفها

**66 عنصراً عربياً** (الدوال: 65، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كيلينبي_داتاساورك_كوب_ساورك_كوب_ساورك` | `kylinpy.datasource.cube_source.CubeSource` | دالة |
| `كيلينبي_داتاساورك_هيف_ساورك_هيف_ساورك` | `kylinpy.datasource.hive_source.HiveSource` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_SQL_كومبيلير` | `kylinpy.sqla_dialect.KylinSQLCompiler` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_SQL_كومبيلير_فيسيت_كولومن` | `kylinpy.sqla_dialect.KylinSQLCompiler.visit_column` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_SQL_كومبيلير_فيسيت_لابيل` | `kylinpy.sqla_dialect.KylinSQLCompiler.visit_label` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت` | `kylinpy.sqla_dialect.KylinDialect` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_إنشاء_كونيكت_ارجس` | `kylinpy.sqla_dialect.KylinDialect.create_connect_args` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_بك_كونسترينت` | `kylinpy.sqla_dialect.KylinDialect.get_pk_constraint` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_تابل_ناميس` | `kylinpy.sqla_dialect.KylinDialect.get_table_names` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_ستشيما_ناميس` | `kylinpy.sqla_dialect.KylinDialect.get_schema_names` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_عرض_ناميس` | `kylinpy.sqla_dialect.KylinDialect.get_view_names` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_فريد_كونسترينتس` | `kylinpy.sqla_dialect.KylinDialect.get_unique_constraints` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_فوريجن_مفاتيح` | `kylinpy.sqla_dialect.KylinDialect.get_foreign_keys` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_كولومنس` | `kylinpy.sqla_dialect.KylinDialect.get_columns` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_جلب_ينديكسيس` | `kylinpy.sqla_dialect.KylinDialect.get_indexes` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_دبابي` | `kylinpy.sqla_dialect.KylinDialect.dbapi` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_دو_يكسيكوت` | `kylinpy.sqla_dialect.KylinDialect.do_execute` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_يملك_تابل` | `kylinpy.sqla_dialect.KylinDialect.has_table` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_يملك_تسلسل` | `kylinpy.sqla_dialect.KylinDialect.has_sequence` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_دياليكت_ينيتياليز` | `kylinpy.sqla_dialect.KylinDialect.initialize` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_يدينتيفير_بريبارير` | `kylinpy.sqla_dialect.KylinIdentifierPreparer` | دالة |
| `كيلينبي_سقلا_دياليكت_كيلين_يدينتيفير_بريبارير_فورمات_لابيل` | `kylinpy.sqla_dialect.KylinIdentifierPreparer.format_label` | دالة |
| `كيلينبي_كلينت_كلينت_ريسبونس` | `kylinpy.client.client.Response` | دالة |
| `كيلينبي_كلينت_كلينت_كلينت` | `kylinpy.client.client.Client` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_HTTP_خطأ` | `kylinpy.client.exceptions.HTTPError` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_باد_ريكويستس_خطأ` | `kylinpy.client.exceptions.BadRequestsError` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_بيلود_تو_لارج_خطأ` | `kylinpy.client.exceptions.PayloadTooLargeError` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_تو_كثير_ريكويستس_خطأ` | `kylinpy.client.exceptions.TooManyRequestsError` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_جاتيوي_مهلة_خطأ` | `kylinpy.client.exceptions.GatewayTimeoutError` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_سيرفيك_ونافيلابل_خطأ` | `kylinpy.client.exceptions.ServiceUnavailableError` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_فوربيدين_خطأ` | `kylinpy.client.exceptions.ForbiddenError` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_ميثود_نوت_الويد_خطأ` | `kylinpy.client.exceptions.MethodNotAllowedError` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_نوت_فاوند_خطأ` | `kylinpy.client.exceptions.NotFoundError` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_هاندل_خطأ` | `kylinpy.client.exceptions.handle_error` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_وناوثوريزيد_خطأ` | `kylinpy.client.exceptions.UnauthorizedError` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_ونسوبورتيد_ميديا_نوع_خطأ` | `kylinpy.client.exceptions.UnsupportedMediaTypeError` | دالة |
| `كيلينبي_كلينت_يكسيبتيونس_ينتيرنال_سيرفير_خطأ` | `kylinpy.client.exceptions.InternalServerError` | دالة |
| `كيلينبي_كيلينبي_بروجيكت` | `kylinpy.kylinpy.Project` | دالة |
| `كيلينبي_كيلينبي_بروجيكت_جلب_داتاساورك` | `kylinpy.kylinpy.Project.get_datasource` | دالة |
| `كيلينبي_كيلينبي_بروجيكت_جلب_ساورك_تابليس` | `kylinpy.kylinpy.Project.get_source_tables` | دالة |
| `كيلينبي_كيلينبي_بروجيكت_كويري` | `kylinpy.kylinpy.Project.query` | دالة |
| `كيلينبي_كيلينبي_دسن_بروكسي` | `kylinpy.kylinpy.dsn_proxy` | دالة |
| `كيلينبي_كيلينبي_كيلين_كلينت` | `kylinpy.kylinpy.KylinClient` | دالة |
| `كيلينبي_كيلينبي_كيلين_كلينت_باسيك_اوث` | `kylinpy.kylinpy.KylinClient.basic_auth` | دالة |
| `كيلينبي_كيلينبي_كيلين_كلينت_ضبط_ف_2_ابي` | `kylinpy.kylinpy.KylinClient.set_v2_api` | دالة |
| `كيلينبي_كيليندب_كورسور` | `kylinpy.kylindb.Cursor` | دالة |
| `كيلينبي_كيليندب_كورسور_أغلق` | `kylinpy.kylindb.Cursor.close` | دالة |
| `كيلينبي_كيليندب_كورسور_سيتاوتبوتسيز` | `kylinpy.kylindb.Cursor.setoutputsize` | دالة |
| `كيلينبي_كيليندب_كورسور_سيتينبوتسيزيس` | `kylinpy.kylindb.Cursor.setinputsizes` | دالة |
| `كيلينبي_كيليندب_كورسور_فيتشال` | `kylinpy.kylindb.Cursor.fetchall` | دالة |
| `كيلينبي_كيليندب_كورسور_فيتشماني` | `kylinpy.kylindb.Cursor.fetchmany` | دالة |
| `كيلينبي_كيليندب_كورسور_فيتشون` | `kylinpy.kylindb.Cursor.fetchone` | دالة |
| `كيلينبي_كيليندب_كورسور_كالبروك` | `kylinpy.kylindb.Cursor.callproc` | دالة |
| `كيلينبي_كيليندب_كورسور_نيكستسيت` | `kylinpy.kylindb.Cursor.nextset` | دالة |
| `كيلينبي_كيليندب_كورسور_يكسيكوت` | `kylinpy.kylindb.Cursor.execute` | دالة |
| `كيلينبي_كيليندب_كورسور_يكسيكوتيماني` | `kylinpy.kylindb.Cursor.executemany` | دالة |
| `كيلينبي_كيليندب_كيلين_DB` | `kylinpy.kylindb.KylinDB` | دالة |
| `كيلينبي_كيليندب_كيلين_DB_أغلق` | `kylinpy.kylindb.KylinDB.close` | دالة |
| `كيلينبي_كيليندب_كيلين_DB_رولباك` | `kylinpy.kylindb.KylinDB.rollback` | دالة |
| `كيلينبي_كيليندب_كيلين_DB_كورسور` | `kylinpy.kylindb.KylinDB.cursor` | دالة |
| `كيلينبي_كيليندب_كيلين_DB_كوميت` | `kylinpy.kylindb.KylinDB.commit` | دالة |
| `كيلينبي_كيليندب_كيلين_DB_كونيكت` | `kylinpy.kylindb.KylinDB.connect` | دالة |
| `كيلينبي_وتيلس_سقلا_أنواع_كيلين_إلى_سقلا` | `kylinpy.utils.sqla_types.kylin_to_sqla` | دالة |
| `كيلينبي_وتيلس_كومبات_اس_ونيكود` | `kylinpy.utils.compat.as_unicode` | دالة |
| `كيلينبي_وتيلس_كيلين_أنواع_كيلين_إلى_بيثون` | `kylinpy.utils.kylin_types.kylin_to_python` | دالة |
| `كيلينبي_وتيلس_كومبات_PY3` | `kylinpy.utils.compat.PY3` | ثابت |
