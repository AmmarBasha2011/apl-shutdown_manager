"""مولّد تلقائياً — مكتبة shutdown_manager لـ APL.

مكتبة shutdown_manager للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shutdown_manager، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHUTDOWN_MANAGER_FUNCS = {
    "شوتدون_ماناجير_ماناجير_شوتدون_ماناجير": "shutdown_manager.manager.ShutdownManager",
    "شوتدون_ماناجير_ماناجير_شوتدون_ماناجير_بدء_بروسيس": "shutdown_manager.manager.ShutdownManager.start_process",
    "شوتدون_ماناجير_ماناجير_شوتدون_ماناجير_ريجيستير_اسينك_لوب": "shutdown_manager.manager.ShutdownManager.register_async_loop",
    "شوتدون_ماناجير_ماناجير_شوتدون_ماناجير_ريجيستير_ثريد": "shutdown_manager.manager.ShutdownManager.register_thread",
    "شوتدون_ماناجير_ماناجير_شوتدون_ماناجير_شاولد_إيقاف": "shutdown_manager.manager.ShutdownManager.should_stop",
    "شوتدون_ماناجير_ماناجير_شوتدون_ماناجير_شوتدون": "shutdown_manager.manager.ShutdownManager.shutdown",
    "شوتدون_ماناجير_ماناجير_شوتدون_ماناجير_شوتدون_اسينك": "shutdown_manager.manager.ShutdownManager.shutdown_async",
}

SHUTDOWN_MANAGER_CONSTS = {
    "شوتدون_ماناجير_ماناجير_HAS_بسوتيل": "shutdown_manager.manager.HAS_PSUTIL",
}

IMPORT_MODULES = ['shutdown_manager', 'shutdown_manager.manager']
IMPORT_CHECK = r"(?<![\w.])(?:shutdown_manager)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHUTDOWN_MANAGER_HELP = [
    "# shutdown_manager - مكتبة shutdown_manager للغة APL",
]

_SHUTDOWN_MANAGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shutdown_manager_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHUTDOWN_MANAGER_CONSTS:
        return SHUTDOWN_MANAGER_CONSTS[word]
    if word in SHUTDOWN_MANAGER_FUNCS:
        return SHUTDOWN_MANAGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHUTDOWN_MANAGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHUTDOWN_MANAGER_TOKEN.sub(_shutdown_manager_replace, text)
