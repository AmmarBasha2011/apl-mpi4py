"""مولّد تلقائياً — مكتبة mpi4py لـ APL.

مكتبة mpi4py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mpi4py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MPI4PY_FUNCS = {
    "مبي_4_بي_بروفيل": "mpi4py.profile",
    "مبي_4_بي_بينتش_بينجبونج": "mpi4py.bench.pingpong",
    "مبي_4_بي_بينتش_رينجتيست": "mpi4py.bench.ringtest",
    "مبي_4_بي_بينتش_فوتوريس": "mpi4py.bench.futures",
    "مبي_4_بي_بينتش_مين": "mpi4py.bench.main",
    "مبي_4_بي_بينتش_هيلورلد": "mpi4py.bench.helloworld",
    "مبي_4_بي_جلب_إعداد": "mpi4py.get_config",
    "مبي_4_بي_جلب_تضمين": "mpi4py.get_include",
    "مبي_4_بي_رك": "mpi4py.Rc",
    "مبي_4_بي_شغّل_شغّل_كوماند_سطر": "mpi4py.run.run_command_line",
    "مبي_4_بي_شغّل_ضبط_ابورت_ستاتوس": "mpi4py.run.set_abort_status",
    "مبي_4_بي_شغّل_مين": "mpi4py.run.main",
}

MPI4PY_CONSTS = {
}

IMPORT_MODULES = ['mpi4py', 'mpi4py.bench', 'mpi4py.run']
IMPORT_CHECK = r"(?<![\w.])(?:mpi4py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MPI4PY_HELP = [
    "# mpi4py - مكتبة mpi4py للغة APL",
]

_MPI4PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mpi4py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MPI4PY_CONSTS:
        return MPI4PY_CONSTS[word]
    if word in MPI4PY_FUNCS:
        return MPI4PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MPI4PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MPI4PY_TOKEN.sub(_mpi4py_replace, text)
