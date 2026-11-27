"""مكتبة arrow للغة APL — كلمات عربية كاملة حول حزمة Python: arrow.

تواريخ وأوقات بمناطقها الزمنية، تحويل وإضافة وتنسيق ووصف بشري.

كل كلمة عربية هنا بتتقابل مع مسار Python كامل، والمكتبة مابتلمسش نواة اللغة.
"""

import re

ARROW_FUNCS = {
    "الوقت_الآن": "arrow.now",
    "الوقت_الآن_عالمي": "arrow.utcnow",
    "وقت_من_قيمة": "arrow.get",
    "وقت_من_طابع": "arrow.Arrow.fromtimestamp",
    "وقت_من_نص": "arrow.Arrow.strptime",
    "وقت_من_تاريخ": "arrow.Arrow.fromdate",
    "وقت_من_تاريخ_وقت": "arrow.Arrow.fromdatetime",
    "وقت_من_رقم_يوم": "arrow.Arrow.fromordinal",
    "مدى_أوقات": "arrow.Arrow.range",
    "مدى_أوقات_ممتد": "arrow.Arrow.span_range",
}

ARROW_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(map(re.escape, ARROW_FUNCS.keys()), key=len, reverse=True)) + r")\s*\("

ARROW_METHODS = {
    "صياغة_الوقت": "format",
    "وصف_بشري_للوقت": "humanize",
    "إضافة_وقت": "shift",
    "استبدال_وقت": "replace",
    "تحويل_لمنطقة": "to",
    "طابع_الوقت": "timestamp",
    "تاريخ_فقط": "date",
    "وقت_فقط": "time",
    "كائن_تاريخ_وقت": "datetime",
    "نص_آيزو": "isoformat",
    "نسخة_وقت": "clone",
    "أول_الوقت": "floor",
    "آخر_الوقت": "ceil",
    "امتداد_وقت": "span",
    "بين_وقتين": "is_between",
    "منطقة_الوقت": "tzinfo",
    "فرق_التوقيت": "utcoffset",
    "يوم_الأسبوع_رقم": "weekday",
    "رقم_اليوم_الآيزو": "isoweekday",
    "أسبوع_آيزو": "isocalendar",
    "عكس_الوصف": "dehumanize",
}

ARROW_METHOD_PATTERN = r"(?<=\.)(" + "|".join(sorted(map(re.escape, ARROW_METHODS.keys()), key=len, reverse=True)) + r")\s*\("

ARROW_PROPS = {
    "سنة_الوقت": "year",
    "شهر_الوقت": "month",
    "يوم_الوقت": "day",
    "ساعة_الوقت": "hour",
    "دقيقة_الوقت": "minute",
    "ثانية_الوقت": "second",
    "ميكروثانية_الوقت": "microsecond",
}

ARROW_PROP_PATTERN = r"(?<=\.)(" + "|".join(sorted(map(re.escape, ARROW_PROPS.keys()), key=len, reverse=True)) + r")(?![\w\u0600-\u06FF])"

IMPORT_MODULES = ['arrow']
IMPORT_CHECK = r"(?<![\w.])(?:arrow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARROW_HELP = [
    "الوقت = الوقت_الآن(\"Africa/Cairo\")",
    "اطبع(الوقت.صياغة_الوقت(\"YYYY-MM-DD\"))",
    "اطبع(الوقت.وصف_بشري_للوقت(locale=\"ar\"))",
]
