"""مولّد تلقائياً — مكتبة botindex لـ APL.

مكتبة botindex للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية botindex، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOTINDEX_FUNCS = {
    "بوتينديكس_كلينت_V_1_كلينت": "botindex.client.V1Client",
    "بوتينديكس_كلينت_V_1_كلينت_ديسكوفير": "botindex.client.V1Client.discover",
    "بوتينديكس_كلينت_V_1_كلينت_سيجنالس": "botindex.client.V1Client.signals",
    "بوتينديكس_كلينت_الفا_كلينت": "botindex.client.AlphaClient",
    "بوتينديكس_كلينت_الفا_كلينت_سكان": "botindex.client.AlphaClient.scan",
    "بوتينديكس_كلينت_بوت_فهرس": "botindex.client.BotIndex",
    "بوتينديكس_كلينت_بوت_فهرس_أغلق": "botindex.client.BotIndex.close",
    "بوتينديكس_كلينت_دوبلير_كلينت": "botindex.client.DopplerClient",
    "بوتينديكس_كلينت_دوبلير_كلينت_لاونتشيس": "botindex.client.DopplerClient.launches",
    "بوتينديكس_كلينت_ديسكوفيري_كلينت": "botindex.client.DiscoveryClient",
    "بوتينديكس_كلينت_ديسكوفيري_كلينت_إحصاءات": "botindex.client.DiscoveryClient.stats",
    "بوتينديكس_كلينت_ديسكوفيري_كلينت_بروفيديرس": "botindex.client.DiscoveryClient.providers",
    "بوتينديكس_كلينت_ديسكوفيري_كلينت_ديسكوفير": "botindex.client.DiscoveryClient.discover",
    "بوتينديكس_كلينت_زورا_كلينت": "botindex.client.ZoraClient",
    "بوتينديكس_كلينت_زورا_كلينت_اتينتيون_مومينتوم": "botindex.client.ZoraClient.attention_momentum",
    "بوتينديكس_كلينت_زورا_كلينت_تريندينج_كوينس": "botindex.client.ZoraClient.trending_coins",
    "بوتينديكس_كلينت_زورا_كلينت_كريتور_سكوريس": "botindex.client.ZoraClient.creator_scores",
    "بوتينديكس_كلينت_كومبليانك_كلينت": "botindex.client.ComplianceClient",
    "بوتينديكس_كلينت_كومبليانك_كلينت_ثريت_رادار": "botindex.client.ComplianceClient.threat_radar",
    "بوتينديكس_كلينت_كومبليانك_كلينت_سيجنال_ديسك": "botindex.client.ComplianceClient.signal_desk",
    "بوتينديكس_كلينت_كومبليانك_كلينت_هيدلينيس": "botindex.client.ComplianceClient.headlines",
    "بوتينديكس_كلينت_كومبليانك_كلينت_وفيرفيو": "botindex.client.ComplianceClient.overview",
    "بوتينديكس_كلينت_كومبليانك_كلينت_يكسبوسور": "botindex.client.ComplianceClient.exposure",
    "بوتينديكس_كلينت_هيبيرليكويد_كلينت": "botindex.client.HyperliquidClient",
    "بوتينديكس_كلينت_هيبيرليكويد_كلينت_فوندينج_ارب": "botindex.client.HyperliquidClient.funding_arb",
    "بوتينديكس_كلينت_هيبيرليكويد_كلينت_كوريلاتيون_ماتريكس": "botindex.client.HyperliquidClient.correlation_matrix",
    "بوتينديكس_كلينت_هيبيرليكويد_كلينت_ليكويداتيون_هيتماب": "botindex.client.HyperliquidClient.liquidation_heatmap",
    "بوتينديكس_كلينت_هيبيرليكويد_كلينت_وهال_اليرتس": "botindex.client.HyperliquidClient.whale_alerts",
    "بوتينديكس_كلينت_هيبيرليكويد_كلينت_وهال_اليرتس_فول": "botindex.client.HyperliquidClient.whale_alerts_full",
    "بوتينديكس_موديلس_ابي_خطأ": "botindex.models.ApiError",
    "بوتينديكس_موديلس_دوبلير_لاونتش": "botindex.models.DopplerLaunch",
    "بوتينديكس_موديلس_زورا_كوين": "botindex.models.ZoraCoin",
    "بوتينديكس_موديلس_سيجنال_ريسبونس": "botindex.models.SignalResponse",
    "بوتينديكس_موديلس_هيبيرليكويد_فوندينج_ارب": "botindex.models.HyperliquidFundingArb",
    "بوتينديكس_موديلس_وهال_اليرت_ريسبونس": "botindex.models.WhaleAlertResponse",
    "بوتينديكس_موديلس_وهال_اليرت_سوماري": "botindex.models.WhaleAlertSummary",
    "بوتينديكس_موديلس_وهال_بوسيتيون": "botindex.models.WhalePosition",
    "بوتينديكس_موديلس_وهال_تراد": "botindex.models.WhaleTrade",
}

BOTINDEX_CONSTS = {
    "بوتينديكس_كلينت_افتراضي_BASE_URL": "botindex.client.DEFAULT_BASE_URL",
}

IMPORT_MODULES = ['botindex', 'botindex.client', 'botindex.models']
IMPORT_CHECK = r"(?<![\w.])(?:botindex)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOTINDEX_HELP = [
    "# botindex - مكتبة botindex للغة APL",
]

_BOTINDEX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _botindex_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOTINDEX_CONSTS:
        return BOTINDEX_CONSTS[word]
    if word in BOTINDEX_FUNCS:
        return BOTINDEX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOTINDEX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOTINDEX_TOKEN.sub(_botindex_replace, text)
