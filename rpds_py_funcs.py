"""مولّد تلقائياً — مكتبة rpds_py لـ APL.

مكتبة rpds للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rpds، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RPDS_PY_FUNCS = {
    "ربدس_ستاك": "rpds.Stack",
    "ربدس_ستاك_اسحب": "rpds.Stack.pop",
    "ربدس_ستاك_اطّلع": "rpds.Stack.peek",
    "ربدس_ستاك_بوش": "rpds.Stack.push",
    "ربدس_قائمة": "rpds.List",
    "ربدس_قائمة_أسقط_أول": "rpds.List.drop_first",
    "ربدس_قائمة_بوش_فرونت": "rpds.List.push_front",
    "ربدس_كويوي": "rpds.Queue",
    "ربدس_كويوي_اطّلع": "rpds.Queue.peek",
    "ربدس_كويوي_ديكويوي": "rpds.Queue.dequeue",
    "ربدس_كويوي_هل_يمبتي": "rpds.Queue.is_empty",
    "ربدس_كويوي_ينكويوي": "rpds.Queue.enqueue",
    "ربدس_هاش_تري_ضبط": "rpds.HashTrieSet",
    "ربدس_هاش_تري_ضبط_أدرج": "rpds.HashTrieSet.insert",
    "ربدس_هاش_تري_ضبط_اتحاد": "rpds.HashTrieSet.union",
    "ربدس_هاش_تري_ضبط_احذف": "rpds.HashTrieSet.remove",
    "ربدس_هاش_تري_ضبط_تجاهل": "rpds.HashTrieSet.discard",
    "ربدس_هاش_تري_ضبط_تقاطع": "rpds.HashTrieSet.intersection",
    "ربدس_هاش_تري_ضبط_حدّث": "rpds.HashTrieSet.update",
    "ربدس_هاش_تري_ضبط_فرق": "rpds.HashTrieSet.difference",
    "ربدس_هاش_تري_ضبط_متماثل_فرق": "rpds.HashTrieSet.symmetric_difference",
    "ربدس_هاش_تري_طبّق": "rpds.HashTrieMap",
    "ربدس_هاش_تري_طبّق_أدرج": "rpds.HashTrieMap.insert",
    "ربدس_هاش_تري_طبّق_احذف": "rpds.HashTrieMap.remove",
    "ربدس_هاش_تري_طبّق_تجاهل": "rpds.HashTrieMap.discard",
    "ربدس_هاش_تري_طبّق_جلب": "rpds.HashTrieMap.get",
    "ربدس_هاش_تري_طبّق_حدّث": "rpds.HashTrieMap.update",
    "ربدس_هاش_تري_طبّق_عناصر": "rpds.HashTrieMap.items",
    "ربدس_هاش_تري_طبّق_فرومكيس": "rpds.HashTrieMap.fromkeys",
    "ربدس_هاش_تري_طبّق_قيم": "rpds.HashTrieMap.values",
    "ربدس_هاش_تري_طبّق_كونفيرت": "rpds.HashTrieMap.convert",
    "ربدس_هاش_تري_طبّق_مفاتيح": "rpds.HashTrieMap.keys",
}

RPDS_PY_CONSTS = {
}

IMPORT_MODULES = ['rpds']
IMPORT_CHECK = r"(?<![\w.])(?:rpds)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RPDS_PY_HELP = [
    "# rpds_py - مكتبة rpds للغة APL",
]

_RPDS_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rpds_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RPDS_PY_CONSTS:
        return RPDS_PY_CONSTS[word]
    if word in RPDS_PY_FUNCS:
        return RPDS_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RPDS_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RPDS_PY_TOKEN.sub(_rpds_py_replace, text)
