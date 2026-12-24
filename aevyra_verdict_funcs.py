"""مولّد تلقائياً — مكتبة aevyra_verdict لـ APL.

مكتبة aevyra_verdict للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aevyra_verdict، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AEVYRA_VERDICT_FUNCS = {
    "ايفيرا_فيرديكت_بروفيديرس_أساس_بروفيدير": "aevyra_verdict.providers.base.Provider",
    "ايفيرا_فيرديكت_بروفيديرس_أساس_بروفيدير_كومبليت": "aevyra_verdict.providers.base.Provider.complete",
    "ايفيرا_فيرديكت_بروفيديرس_أساس_كومبليتيون_نتيجة": "aevyra_verdict.providers.base.CompletionResult",
    "ايفيرا_فيرديكت_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_بروفيدير": "aevyra_verdict.providers.anthropic_provider.AnthropicProvider",
    "ايفيرا_فيرديكت_بروفيديرس_انثروبيك_بروفيدير_انثروبيك_بروفيدير_كومبليت": "aevyra_verdict.providers.anthropic_provider.AnthropicProvider.complete",
    "ايفيرا_فيرديكت_بروفيديرس_جلب_بروفيدير": "aevyra_verdict.providers.get_provider",
    "ايفيرا_فيرديكت_بروفيديرس_جوجل_بروفيدير_جوجل_بروفيدير": "aevyra_verdict.providers.google_provider.GoogleProvider",
    "ايفيرا_فيرديكت_بروفيديرس_جوجل_بروفيدير_جوجل_بروفيدير_كومبليت": "aevyra_verdict.providers.google_provider.GoogleProvider.complete",
    "ايفيرا_فيرديكت_بروفيديرس_ريجيستير_بروفيدير": "aevyra_verdict.providers.register_provider",
    "ايفيرا_فيرديكت_بروفيديرس_قائمة_بروفيديرس": "aevyra_verdict.providers.list_providers",
    "ايفيرا_فيرديكت_بروفيديرس_كوهير_بروفيدير_كوهير_بروفيدير": "aevyra_verdict.providers.cohere_provider.CohereProvider",
    "ايفيرا_فيرديكت_بروفيديرس_كوهير_بروفيدير_كوهير_بروفيدير_كومبليت": "aevyra_verdict.providers.cohere_provider.CohereProvider.complete",
    "ايفيرا_فيرديكت_بروفيديرس_ميسترال_بروفيدير_ميسترال_بروفيدير": "aevyra_verdict.providers.mistral_provider.MistralProvider",
    "ايفيرا_فيرديكت_بروفيديرس_ميسترال_بروفيدير_ميسترال_بروفيدير_كومبليت": "aevyra_verdict.providers.mistral_provider.MistralProvider.complete",
    "ايفيرا_فيرديكت_بروفيديرس_وبينراوتير_بروفيدير_افتح_راوتير_بروفيدير": "aevyra_verdict.providers.openrouter_provider.OpenRouterProvider",
    "ايفيرا_فيرديكت_بروفيديرس_وبينراوتير_بروفيدير_افتح_راوتير_بروفيدير_كومبليت": "aevyra_verdict.providers.openrouter_provider.OpenRouterProvider.complete",
    "ايفيرا_فيرديكت_بروفيديرس_وبيني_بروفيدير_افتح_AI_بروفيدير": "aevyra_verdict.providers.openai_provider.OpenAIProvider",
    "ايفيرا_فيرديكت_بروفيديرس_وبيني_بروفيدير_افتح_AI_بروفيدير_كومبليت": "aevyra_verdict.providers.openai_provider.OpenAIProvider.complete",
    "ايفيرا_فيرديكت_داتاسيت_داتاسيت": "aevyra_verdict.dataset.Dataset",
    "ايفيرا_فيرديكت_داتاسيت_داتاسيت_سوماري": "aevyra_verdict.dataset.Dataset.summary",
    "ايفيرا_فيرديكت_داتاسيت_داتاسيت_صفّي": "aevyra_verdict.dataset.Dataset.filter",
    "ايفيرا_فيرديكت_داتاسيت_داتاسيت_فروم_جسونل": "aevyra_verdict.dataset.Dataset.from_jsonl",
    "ايفيرا_فيرديكت_داتاسيت_داتاسيت_فروم_قائمة": "aevyra_verdict.dataset.Dataset.from_list",
    "ايفيرا_فيرديكت_داتاسيت_داتاسيت_فروم_كسف": "aevyra_verdict.dataset.Dataset.from_csv",
    "ايفيرا_فيرديكت_داتاسيت_داتاسيت_يملك_يديلس": "aevyra_verdict.dataset.Dataset.has_ideals",
    "ايفيرا_فيرديكت_داتاسيت_كونفيرساتيون": "aevyra_verdict.dataset.Conversation",
    "ايفيرا_فيرديكت_داتاسيت_كونفيرساتيون_فروم_قاموس": "aevyra_verdict.dataset.Conversation.from_dict",
    "ايفيرا_فيرديكت_داتاسيت_ميساج": "aevyra_verdict.dataset.Message",
    "ايفيرا_فيرديكت_داتاسيت_ميساج_إلى_قاموس": "aevyra_verdict.dataset.Message.to_dict",
    "ايفيرا_فيرديكت_داتاسيت_ميساج_فروم_قاموس": "aevyra_verdict.dataset.Message.from_dict",
    "ايفيرا_فيرديكت_رونير_شغّل_إعداد": "aevyra_verdict.runner.RunConfig",
    "ايفيرا_فيرديكت_رونير_يفال_رونير": "aevyra_verdict.runner.EvalRunner",
    "ايفيرا_فيرديكت_رونير_يفال_رونير_أضف_بروفيدير": "aevyra_verdict.runner.EvalRunner.add_provider",
    "ايفيرا_فيرديكت_رونير_يفال_رونير_أضف_بروفيدير_ينستانك": "aevyra_verdict.runner.EvalRunner.add_provider_instance",
    "ايفيرا_فيرديكت_رونير_يفال_رونير_أضف_متري": "aevyra_verdict.runner.EvalRunner.add_metric",
    "ايفيرا_فيرديكت_رونير_يفال_رونير_شغّل": "aevyra_verdict.runner.EvalRunner.run",
    "ايفيرا_فيرديكت_ريسولتس_موديل_نتيجة": "aevyra_verdict.results.ModelResult",
    "ايفيرا_فيرديكت_ريسولتس_موديل_نتيجة_إجمالي_توكينس": "aevyra_verdict.results.ModelResult.total_tokens",
    "ايفيرا_فيرديكت_ريسولتس_موديل_نتيجة_ستديف_سكور": "aevyra_verdict.results.ModelResult.stdev_score",
    "ايفيرا_فيرديكت_ريسولتس_موديل_نتيجة_متوسط_سكور": "aevyra_verdict.results.ModelResult.mean_score",
    "ايفيرا_فيرديكت_ريسولتس_موديل_نتيجة_متوسط_لاتينسي_مس": "aevyra_verdict.results.ModelResult.mean_latency_ms",
    "ايفيرا_فيرديكت_ريسولتس_موديل_نتيجة_وسيط_سكور": "aevyra_verdict.results.ModelResult.median_score",
    "ايفيرا_فيرديكت_ريسولتس_يفال_ريسولتس": "aevyra_verdict.results.EvalResults",
    "ايفيرا_فيرديكت_ريسولتس_يفال_ريسولتس_إلى_جسون": "aevyra_verdict.results.EvalResults.to_json",
    "ايفيرا_فيرديكت_ريسولتس_يفال_ريسولتس_إلى_داتافرام": "aevyra_verdict.results.EvalResults.to_dataframe",
    "ايفيرا_فيرديكت_ريسولتس_يفال_ريسولتس_سوماري": "aevyra_verdict.results.EvalResults.summary",
    "ايفيرا_فيرديكت_ريسولتس_يفال_ريسولتس_كومبار": "aevyra_verdict.results.EvalResults.compare",
    "ايفيرا_فيرديكت_كلي_بروفيديرس": "aevyra_verdict.cli.providers",
    "ايفيرا_فيرديكت_كلي_شغّل": "aevyra_verdict.cli.run",
    "ايفيرا_فيرديكت_كلي_مين": "aevyra_verdict.cli.main",
    "ايفيرا_فيرديكت_كلي_ينسبيكت": "aevyra_verdict.cli.inspect",
    "ايفيرا_فيرديكت_ميتريكس_أساس_سكور_نتيجة": "aevyra_verdict.metrics.base.ScoreResult",
    "ايفيرا_فيرديكت_ميتريكس_أساس_متري": "aevyra_verdict.metrics.base.Metric",
    "ايفيرا_فيرديكت_ميتريكس_أساس_متري_سكور": "aevyra_verdict.metrics.base.Metric.score",
    "ايفيرا_فيرديكت_ميتريكس_جودج_LLM_جودج": "aevyra_verdict.metrics.judge.LLMJudge",
    "ايفيرا_فيرديكت_ميتريكس_جودج_LLM_جودج_سكور": "aevyra_verdict.metrics.judge.LLMJudge.score",
    "ايفيرا_فيرديكت_ميتريكس_ريفيرينك_بليو_سكور": "aevyra_verdict.metrics.reference.BleuScore",
    "ايفيرا_فيرديكت_ميتريكس_ريفيرينك_بليو_سكور_سكور": "aevyra_verdict.metrics.reference.BleuScore.score",
    "ايفيرا_فيرديكت_ميتريكس_ريفيرينك_راوج_سكور": "aevyra_verdict.metrics.reference.RougeScore",
    "ايفيرا_فيرديكت_ميتريكس_ريفيرينك_راوج_سكور_سكور": "aevyra_verdict.metrics.reference.RougeScore.score",
    "ايفيرا_فيرديكت_ميتريكس_ريفيرينك_يكساكت_طابق": "aevyra_verdict.metrics.reference.ExactMatch",
    "ايفيرا_فيرديكت_ميتريكس_ريفيرينك_يكساكت_طابق_سكور": "aevyra_verdict.metrics.reference.ExactMatch.score",
    "ايفيرا_فيرديكت_ميتريكس_كوستوم_كوستوم_متري": "aevyra_verdict.metrics.custom.CustomMetric",
    "ايفيرا_فيرديكت_ميتريكس_كوستوم_كوستوم_متري_سكور": "aevyra_verdict.metrics.custom.CustomMetric.score",
}

AEVYRA_VERDICT_CONSTS = {
}

IMPORT_MODULES = ['aevyra_verdict', 'aevyra_verdict.cli', 'aevyra_verdict.dataset', 'aevyra_verdict.metrics.base', 'aevyra_verdict.metrics.custom', 'aevyra_verdict.metrics.judge', 'aevyra_verdict.metrics.reference', 'aevyra_verdict.providers', 'aevyra_verdict.providers.anthropic_provider', 'aevyra_verdict.providers.base', 'aevyra_verdict.providers.cohere_provider', 'aevyra_verdict.providers.google_provider', 'aevyra_verdict.providers.mistral_provider', 'aevyra_verdict.providers.openai_provider', 'aevyra_verdict.providers.openrouter_provider', 'aevyra_verdict.results', 'aevyra_verdict.runner']
IMPORT_CHECK = r"(?<![\w.])(?:aevyra_verdict)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AEVYRA_VERDICT_HELP = [
    "# aevyra_verdict - مكتبة aevyra_verdict للغة APL",
]

_AEVYRA_VERDICT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aevyra_verdict_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AEVYRA_VERDICT_CONSTS:
        return AEVYRA_VERDICT_CONSTS[word]
    if word in AEVYRA_VERDICT_FUNCS:
        return AEVYRA_VERDICT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AEVYRA_VERDICT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AEVYRA_VERDICT_TOKEN.sub(_aevyra_verdict_replace, text)
