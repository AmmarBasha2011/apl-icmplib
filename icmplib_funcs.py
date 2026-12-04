"""مولّد تلقائياً — مكتبة icmplib لـ APL.

مكتبة icmplib للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية icmplib، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ICMPLIB_FUNCS = {
    "يكمبليب_سوكيتس_ICMP_سوكيت": "icmplib.sockets.ICMPSocket",
    "يكمبليب_سوكيتس_ICMP_سوكيت_أغلق": "icmplib.sockets.ICMPSocket.close",
    "يكمبليب_سوكيتس_ICMP_سوكيت_ريسيف": "icmplib.sockets.ICMPSocket.receive",
    "يكمبليب_سوكيتس_ICMP_سوكيت_سيند": "icmplib.sockets.ICMPSocket.send",
    "يكمبليب_سوكيتس_ICM_بف_4_سوكيت": "icmplib.sockets.ICMPv4Socket",
    "يكمبليب_سوكيتس_ICM_بف_6_سوكيت": "icmplib.sockets.ICMPv6Socket",
    "يكمبليب_سوكيتس_اسينك_سوكيت": "icmplib.sockets.AsyncSocket",
    "يكمبليب_سوكيتس_اسينك_سوكيت_أغلق": "icmplib.sockets.AsyncSocket.close",
    "يكمبليب_سوكيتس_اسينك_سوكيت_ديتاتش": "icmplib.sockets.AsyncSocket.detach",
    "يكمبليب_سوكيتس_اسينك_سوكيت_ريسيف": "icmplib.sockets.AsyncSocket.receive",
    "يكمبليب_موديلس_ICMP_ريبلي": "icmplib.models.ICMPReply",
    "يكمبليب_موديلس_ICMP_ريبلي_ريس_فور_ستاتوس": "icmplib.models.ICMPReply.raise_for_status",
    "يكمبليب_موديلس_ICMP_ريكويست": "icmplib.models.ICMPRequest",
    "يكمبليب_موديلس_هوب": "icmplib.models.Hop",
    "يكمبليب_موديلس_هوست": "icmplib.models.Host",
    "يكمبليب_وتيلس_اسينك_ريسولف": "icmplib.utils.async_resolve",
    "يكمبليب_وتيلس_ريسولف": "icmplib.utils.resolve",
    "يكمبليب_وتيلس_عشوائي_بيت_ميساج": "icmplib.utils.random_byte_message",
    "يكمبليب_وتيلس_فريد_يدينتيفير": "icmplib.utils.unique_identifier",
    "يكمبليب_وتيلس_هل_هوستنام": "icmplib.utils.is_hostname",
    "يكمبليب_وتيلس_هل_يبف_4_ادريس": "icmplib.utils.is_ipv4_address",
    "يكمبليب_وتيلس_هل_يبف_6_ادريس": "icmplib.utils.is_ipv6_address",
    "يكمبليب_يكسيبتيونس_ICMP_خطأ": "icmplib.exceptions.ICMPError",
    "يكمبليب_يكسيبتيونس_ICMP_سوكيت_خطأ": "icmplib.exceptions.ICMPSocketError",
    "يكمبليب_يكسيبتيونس_ICMP_ليب_خطأ": "icmplib.exceptions.ICMPLibError",
    "يكمبليب_يكسيبتيونس_ICM_بف_4_ديستيناتيون_ونريتشابل": "icmplib.exceptions.ICMPv4DestinationUnreachable",
    "يكمبليب_يكسيبتيونس_ICM_بف_4_وقت_يكسيديد": "icmplib.exceptions.ICMPv4TimeExceeded",
    "يكمبليب_يكسيبتيونس_ICM_بف_6_ديستيناتيون_ونريتشابل": "icmplib.exceptions.ICMPv6DestinationUnreachable",
    "يكمبليب_يكسيبتيونس_ICM_بف_6_وقت_يكسيديد": "icmplib.exceptions.ICMPv6TimeExceeded",
    "يكمبليب_يكسيبتيونس_اسم_لوكوب_خطأ": "icmplib.exceptions.NameLookupError",
    "يكمبليب_يكسيبتيونس_ديستيناتيون_ونريتشابل": "icmplib.exceptions.DestinationUnreachable",
    "يكمبليب_يكسيبتيونس_سوكيت_ادريس_خطأ": "icmplib.exceptions.SocketAddressError",
    "يكمبليب_يكسيبتيونس_سوكيت_برودكاست_خطأ": "icmplib.exceptions.SocketBroadcastError",
    "يكمبليب_يكسيبتيونس_سوكيت_بيرميسيون_خطأ": "icmplib.exceptions.SocketPermissionError",
    "يكمبليب_يكسيبتيونس_سوكيت_ونافيلابل_خطأ": "icmplib.exceptions.SocketUnavailableError",
    "يكمبليب_يكسيبتيونس_مهلة_يكسيديد": "icmplib.exceptions.TimeoutExceeded",
    "يكمبليب_يكسيبتيونس_وقت_يكسيديد": "icmplib.exceptions.TimeExceeded",
}

ICMPLIB_CONSTS = {
    "يكمبليب_PID": "icmplib.PID",
    "يكمبليب_سوكيتس_بلاتفورم_LINUX": "icmplib.sockets.PLATFORM_LINUX",
    "يكمبليب_سوكيتس_بلاتفورم_MACOS": "icmplib.sockets.PLATFORM_MACOS",
    "يكمبليب_سوكيتس_بلاتفورم_نوافذ": "icmplib.sockets.PLATFORM_WINDOWS",
    "يكمبليب_وتيلس_PID": "icmplib.utils.PID",
    "يكمبليب_وتيلس_بلاتفورم_LINUX": "icmplib.utils.PLATFORM_LINUX",
    "يكمبليب_وتيلس_بلاتفورم_MACOS": "icmplib.utils.PLATFORM_MACOS",
    "يكمبليب_وتيلس_بلاتفورم_نوافذ": "icmplib.utils.PLATFORM_WINDOWS",
}

IMPORT_MODULES = ['icmplib', 'icmplib.exceptions', 'icmplib.models', 'icmplib.multiping', 'icmplib.ping', 'icmplib.sockets', 'icmplib.traceroute', 'icmplib.utils']
IMPORT_CHECK = r"(?<![\w.])(?:icmplib)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ICMPLIB_HELP = [
    "# icmplib - مكتبة icmplib للغة APL",
]

_ICMPLIB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _icmplib_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ICMPLIB_CONSTS:
        return ICMPLIB_CONSTS[word]
    if word in ICMPLIB_FUNCS:
        return ICMPLIB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ICMPLIB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ICMPLIB_TOKEN.sub(_icmplib_replace, text)
