"""مولّد تلقائياً — مكتبة yahooquery لـ APL.

مكتبة yahooquery للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية yahooquery، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

YAHOOQUERY_FUNCS = {
    "ياهوكويري_تيكير_تيكير": "yahooquery.ticker.Ticker",
    "ياهوكويري_تيكير_تيكير_ب_بالانك_شيت": "yahooquery.ticker.Ticker.p_balance_sheet",
    "ياهوكويري_تيكير_تيكير_ب_جلب_فينانسيال_بيانات": "yahooquery.ticker.Ticker.p_get_financial_data",
    "ياهوكويري_تيكير_تيكير_ب_ريبورتس": "yahooquery.ticker.Ticker.p_reports",
    "ياهوكويري_تيكير_تيكير_ب_فالواتيون_ميسوريس": "yahooquery.ticker.Ticker.p_valuation_measures",
    "ياهوكويري_تيكير_تيكير_ب_كاش_فلو": "yahooquery.ticker.Ticker.p_cash_flow",
    "ياهوكويري_تيكير_تيكير_ب_كل_فينانسيال_بيانات": "yahooquery.ticker.Ticker.p_all_financial_data",
    "ياهوكويري_تيكير_تيكير_ب_يديس": "yahooquery.ticker.Ticker.p_ideas",
    "ياهوكويري_تيكير_تيكير_ب_ينكوم_ستاتيمينت": "yahooquery.ticker.Ticker.p_income_statement",
    "ياهوكويري_تيكير_تيكير_بالانك_شيت": "yahooquery.ticker.Ticker.balance_sheet",
    "ياهوكويري_تيكير_تيكير_جلب_فينانسيال_بيانات": "yahooquery.ticker.Ticker.get_financial_data",
    "ياهوكويري_تيكير_تيكير_جلب_مودوليس": "yahooquery.ticker.Ticker.get_modules",
    "ياهوكويري_تيكير_تيكير_ديفيديند_هيستوري": "yahooquery.ticker.Ticker.dividend_history",
    "ياهوكويري_تيكير_تيكير_كاش_فلو": "yahooquery.ticker.Ticker.cash_flow",
    "ياهوكويري_تيكير_تيكير_كل_فينانسيال_بيانات": "yahooquery.ticker.Ticker.all_financial_data",
    "ياهوكويري_تيكير_تيكير_نيوس": "yahooquery.ticker.Ticker.news",
    "ياهوكويري_تيكير_تيكير_هيستوري": "yahooquery.ticker.Ticker.history",
    "ياهوكويري_تيكير_تيكير_ينكوم_ستاتيمينت": "yahooquery.ticker.Ticker.income_statement",
    "ياهوكويري_ريسيرتش_ريسيرتش": "yahooquery.research.Research",
    "ياهوكويري_ريسيرتش_ريسيرتش_تراديس": "yahooquery.research.Research.trades",
    "ياهوكويري_ريسيرتش_ريسيرتش_ريبورتس": "yahooquery.research.Research.reports",
    "ياهوكويري_سكرينير_سكرينير": "yahooquery.screener.Screener",
    "ياهوكويري_سكرينير_سكرينير_جلب_سكرينيرس": "yahooquery.screener.Screener.get_screeners",
    "ياهوكويري_سيسيون_ماناجيمينت_جلب_كرومب": "yahooquery.session_management.get_crumb",
    "ياهوكويري_سيسيون_ماناجيمينت_سيتوب_سيسيون": "yahooquery.session_management.setup_session",
    "ياهوكويري_سيسيون_ماناجيمينت_ينيتياليز_سيسيون": "yahooquery.session_management.initialize_session",
    "ياهوكويري_ميسك_جلب_تريندينج": "yahooquery.misc.get_trending",
    "ياهوكويري_ميسك_جلب_كورينسيس": "yahooquery.misc.get_currencies",
    "ياهوكويري_ميسك_جلب_ماركيت_سوماري": "yahooquery.misc.get_market_summary",
    "ياهوكويري_ميسك_جلب_يكستشانجيس": "yahooquery.misc.get_exchanges",
    "ياهوكويري_ميسك_سيرتش": "yahooquery.misc.search",
    "ياهوكويري_هيدليس_ياهو_فينانك_هيدليس": "yahooquery.headless.YahooFinanceHeadless",
    "ياهوكويري_هيدليس_ياهو_فينانك_هيدليس_لوجين": "yahooquery.headless.YahooFinanceHeadless.login",
    "ياهوكويري_وتيلس_سطّح_قائمة": "yahooquery.utils.flatten_list",
    "ياهوكويري_وتيلس_كونفيرت_إلى_تيميستامب": "yahooquery.utils.convert_to_timestamp",
    "ياهوكويري_وتيلس_كونفيرت_إلى_قائمة": "yahooquery.utils.convert_to_list",
    "ياهوكويري_وتيلس_هيستوري_داتافرام": "yahooquery.utils.history_dataframe",
}

YAHOOQUERY_CONSTS = {
    "ياهوكويري_سيسيون_ماناجيمينت_CRUMB_فيلور": "yahooquery.session_management.CRUMB_FAILURE",
    "ياهوكويري_سيسيون_ماناجيمينت_افتراضي_SETUP_ريتريس": "yahooquery.session_management.DEFAULT_SETUP_RETRIES",
    "ياهوكويري_سيسيون_ماناجيمينت_افتراضي_سيسيون_URL": "yahooquery.session_management.DEFAULT_SESSION_URL",
    "ياهوكويري_سيسيون_ماناجيمينت_افتراضي_مهلة": "yahooquery.session_management.DEFAULT_TIMEOUT",
    "ياهوكويري_ميسك_BASE_URL": "yahooquery.misc.BASE_URL",
    "ياهوكويري_هيدليس_ياهو_فينانك_هيدليس_LOGIN_URL": "yahooquery.headless.YahooFinanceHeadless.LOGIN_URL",
}

IMPORT_MODULES = ['yahooquery', 'yahooquery.headless', 'yahooquery.misc', 'yahooquery.research', 'yahooquery.screener', 'yahooquery.session_management', 'yahooquery.ticker', 'yahooquery.utils']
IMPORT_CHECK = r"(?<![\w.])(?:yahooquery)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

YAHOOQUERY_HELP = [
    "# yahooquery - مكتبة yahooquery للغة APL",
]

_YAHOOQUERY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _yahooquery_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in YAHOOQUERY_CONSTS:
        return YAHOOQUERY_CONSTS[word]
    if word in YAHOOQUERY_FUNCS:
        return YAHOOQUERY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def YAHOOQUERY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _YAHOOQUERY_TOKEN.sub(_yahooquery_replace, text)
