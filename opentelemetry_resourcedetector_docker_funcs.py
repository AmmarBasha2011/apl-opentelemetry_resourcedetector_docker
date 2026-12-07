"""مولّد تلقائياً — مكتبة opentelemetry_resourcedetector_docker لـ APL.

مكتبة opentelemetry_resourcedetector_docker للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية opentelemetry_resourcedetector_docker، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENTELEMETRY_RESOURCEDETECTOR_DOCKER_FUNCS = {
    "وبينتيليميتري_ريساورسيديتيكتور_دوكير_دوكير_ريساورك_ديتيكتور": "opentelemetry_resourcedetector_docker.DockerResourceDetector",
    "وبينتيليميتري_ريساورسيديتيكتور_دوكير_دوكير_ريساورك_ديتيكتور_ديتيكت": "opentelemetry_resourcedetector_docker.DockerResourceDetector.detect",
    "وبينتيليميتري_ريساورسيديتيكتور_دوكير_دوكير_ريساورك_ديتيكتور_رونينج_ين_دوكير": "opentelemetry_resourcedetector_docker.DockerResourceDetector.running_in_docker",
    "وبينتيليميتري_ريساورسيديتيكتور_دوكير_دوكير_ريساورك_ديتيكتور_كجراوب_أسطر": "opentelemetry_resourcedetector_docker.DockerResourceDetector.cgroup_lines",
    "وبينتيليميتري_ريساورسيديتيكتور_دوكير_دوكير_ريساورك_ديتيكتور_كونتينير_يد": "opentelemetry_resourcedetector_docker.DockerResourceDetector.container_id",
    "وبينتيليميتري_ريساورسيديتيكتور_دوكير_دوكير_ريساورك_ديتيكتور_ماونتس": "opentelemetry_resourcedetector_docker.DockerResourceDetector.mounts",
    "وبينتيليميتري_ريساورسيديتيكتور_دوكير_نوت_ين_دوكير": "opentelemetry_resourcedetector_docker.NotInDocker",
}

OPENTELEMETRY_RESOURCEDETECTOR_DOCKER_CONSTS = {
    "وبينتيليميتري_ريساورسيديتيكتور_دوكير_كونتينير_ID": "opentelemetry_resourcedetector_docker.CONTAINER_ID",
    "وبينتيليميتري_ريساورسيديتيكتور_دوكير_كونتينير_رونتيم": "opentelemetry_resourcedetector_docker.CONTAINER_RUNTIME",
}

IMPORT_MODULES = ['opentelemetry_resourcedetector_docker']
IMPORT_CHECK = r"(?<![\w.])(?:opentelemetry_resourcedetector_docker)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENTELEMETRY_RESOURCEDETECTOR_DOCKER_HELP = [
    "# opentelemetry_resourcedetector_docker - مكتبة opentelemetry_resourcedetector_docker للغة APL",
]

_OPENTELEMETRY_RESOURCEDETECTOR_DOCKER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _opentelemetry_resourcedetector_docker_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENTELEMETRY_RESOURCEDETECTOR_DOCKER_CONSTS:
        return OPENTELEMETRY_RESOURCEDETECTOR_DOCKER_CONSTS[word]
    if word in OPENTELEMETRY_RESOURCEDETECTOR_DOCKER_FUNCS:
        return OPENTELEMETRY_RESOURCEDETECTOR_DOCKER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENTELEMETRY_RESOURCEDETECTOR_DOCKER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENTELEMETRY_RESOURCEDETECTOR_DOCKER_TOKEN.sub(_opentelemetry_resourcedetector_docker_replace, text)
