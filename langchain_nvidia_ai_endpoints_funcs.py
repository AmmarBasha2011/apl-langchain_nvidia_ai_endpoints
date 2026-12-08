"""مولّد تلقائياً — مكتبة langchain_nvidia_ai_endpoints لـ APL.

مكتبة langchain_nvidia_ai_endpoints للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_nvidia_ai_endpoints، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_NVIDIA_AI_ENDPOINTS_FUNCS = {
    "لانجتشين_نفيديا_ي_يندبوينتس_تشات_موديلس_بارس_ثينكينج_كونتينت": "langchain_nvidia_ai_endpoints.chat_models.parse_thinking_content",
    "لانجتشين_نفيديا_ي_يندبوينتس_تشات_موديلس_تشات_نفيديا": "langchain_nvidia_ai_endpoints.chat_models.ChatNVIDIA",
    "لانجتشين_نفيديا_ي_يندبوينتس_تشات_موديلس_تشات_نفيديا_بويلد_يكسترا": "langchain_nvidia_ai_endpoints.chat_models.ChatNVIDIA.build_extra",
    "لانجتشين_نفيديا_ي_يندبوينتس_تشات_موديلس_تشات_نفيديا_بيند_تولس": "langchain_nvidia_ai_endpoints.chat_models.ChatNVIDIA.bind_tools",
    "لانجتشين_نفيديا_ي_يندبوينتس_تشات_موديلس_تشات_نفيديا_بيند_فونكتيونس": "langchain_nvidia_ai_endpoints.chat_models.ChatNVIDIA.bind_functions",
    "لانجتشين_نفيديا_ي_يندبوينتس_تشات_موديلس_تشات_نفيديا_جلب_افيلابل_موديلس": "langchain_nvidia_ai_endpoints.chat_models.ChatNVIDIA.get_available_models",
    "لانجتشين_نفيديا_ي_يندبوينتس_تشات_موديلس_تشات_نفيديا_موديل_بوست_ينيت": "langchain_nvidia_ai_endpoints.chat_models.ChatNVIDIA.model_post_init",
    "لانجتشين_نفيديا_ي_يندبوينتس_تشات_موديلس_تشات_نفيديا_ويث_ثينكينج_نمط": "langchain_nvidia_ai_endpoints.chat_models.ChatNVIDIA.with_thinking_mode",
    "لانجتشين_نفيديا_ي_يندبوينتس_تشات_موديلس_تشات_نفيديا_ويث_ستروكتوريد_اوتبوت": "langchain_nvidia_ai_endpoints.chat_models.ChatNVIDIA.with_structured_output",
    "لانجتشين_نفيديا_ي_يندبوينتس_تشات_موديلس_دينامو_تشات_نفيديا_دينامو": "langchain_nvidia_ai_endpoints.chat_models_dynamo.ChatNVIDIADynamo",
    "لانجتشين_نفيديا_ي_يندبوينتس_تشات_موديلس_دينامو_تشات_نفيديا_دينامو_موديل_بوست_ينيت": "langchain_nvidia_ai_endpoints.chat_models_dynamo.ChatNVIDIADynamo.model_post_init",
    "لانجتشين_نفيديا_ي_يندبوينتس_ديكوراتورس_جلب_ينفيرينك_بريوريتي": "langchain_nvidia_ai_endpoints.decorators.get_inference_priority",
    "لانجتشين_نفيديا_ي_يندبوينتس_ديكوراتورس_ينفيرينك_بريوريتي": "langchain_nvidia_ai_endpoints.decorators.inference_priority",
    "لانجتشين_نفيديا_ي_يندبوينتس_ريتريفيرس_نفيدياراج_خطأ": "langchain_nvidia_ai_endpoints.retrievers.NVIDIARAGError",
    "لانجتشين_نفيديا_ي_يندبوينتس_ريتريفيرس_نفيدياراج_ريتريفير": "langchain_nvidia_ai_endpoints.retrievers.NVIDIARAGRetriever",
    "لانجتشين_نفيديا_ي_يندبوينتس_ريتريفيرس_نفيدياراج_ريتريفير_موديل_بوست_ينيت": "langchain_nvidia_ai_endpoints.retrievers.NVIDIARAGRetriever.model_post_init",
    "لانجتشين_نفيديا_ي_يندبوينتس_ريتريفيرس_نفيدياراج_سيرفير_خطأ": "langchain_nvidia_ai_endpoints.retrievers.NVIDIARAGServerError",
    "لانجتشين_نفيديا_ي_يندبوينتس_ريتريفيرس_نفيدياراج_فاليداتيون_خطأ": "langchain_nvidia_ai_endpoints.retrievers.NVIDIARAGValidationError",
    "لانجتشين_نفيديا_ي_يندبوينتس_ريتريفيرس_نفيدياراج_كونيكتيون_خطأ": "langchain_nvidia_ai_endpoints.retrievers.NVIDIARAGConnectionError",
    "لانجتشين_نفيديا_ي_يندبوينتس_ريرانكينج_رانكينج": "langchain_nvidia_ai_endpoints.reranking.Ranking",
    "لانجتشين_نفيديا_ي_يندبوينتس_ريرانكينج_نفيديا_ريرانك": "langchain_nvidia_ai_endpoints.reranking.NVIDIARerank",
    "لانجتشين_نفيديا_ي_يندبوينتس_ريرانكينج_نفيديا_ريرانك_اكومبريس_دوكومينتس": "langchain_nvidia_ai_endpoints.reranking.NVIDIARerank.acompress_documents",
    "لانجتشين_نفيديا_ي_يندبوينتس_ريرانكينج_نفيديا_ريرانك_جلب_افيلابل_موديلس": "langchain_nvidia_ai_endpoints.reranking.NVIDIARerank.get_available_models",
    "لانجتشين_نفيديا_ي_يندبوينتس_ريرانكينج_نفيديا_ريرانك_كومبريس_دوكومينتس": "langchain_nvidia_ai_endpoints.reranking.NVIDIARerank.compress_documents",
    "لانجتشين_نفيديا_ي_يندبوينتس_ريرانكينج_نفيديا_ريرانك_موديل_بوست_ينيت": "langchain_nvidia_ai_endpoints.reranking.NVIDIARerank.model_post_init",
    "لانجتشين_نفيديا_ي_يندبوينتس_كالباكس_جلب_توكين_كوست_فور_موديل": "langchain_nvidia_ai_endpoints.callbacks.get_token_cost_for_model",
    "لانجتشين_نفيديا_ي_يندبوينتس_كالباكس_جلب_وساج_رد_نداء": "langchain_nvidia_ai_endpoints.callbacks.get_usage_callback",
    "لانجتشين_نفيديا_ي_يندبوينتس_كالباكس_ستاندارديز_موديل_اسم": "langchain_nvidia_ai_endpoints.callbacks.standardize_model_name",
    "لانجتشين_نفيديا_ي_يندبوينتس_كالباكس_وساج_رد_نداء_هاندلير": "langchain_nvidia_ai_endpoints.callbacks.UsageCallbackHandler",
    "لانجتشين_نفيديا_ي_يندبوينتس_كالباكس_وساج_رد_نداء_هاندلير_ريسيت": "langchain_nvidia_ai_endpoints.callbacks.UsageCallbackHandler.reset",
    "لانجتشين_نفيديا_ي_يندبوينتس_كالباكس_وساج_رد_نداء_هاندلير_عند_لم_بدء": "langchain_nvidia_ai_endpoints.callbacks.UsageCallbackHandler.on_llm_start",
    "لانجتشين_نفيديا_ي_يندبوينتس_كالباكس_وساج_رد_نداء_هاندلير_عند_لم_جديد_توكين": "langchain_nvidia_ai_endpoints.callbacks.UsageCallbackHandler.on_llm_new_token",
    "لانجتشين_نفيديا_ي_يندبوينتس_كالباكس_وساج_رد_نداء_هاندلير_عند_لم_نهاية": "langchain_nvidia_ai_endpoints.callbacks.UsageCallbackHandler.on_llm_end",
    "لانجتشين_نفيديا_ي_يندبوينتس_لم_نفيديا": "langchain_nvidia_ai_endpoints.llm.NVIDIA",
    "لانجتشين_نفيديا_ي_يندبوينتس_لم_نفيديا_جلب_افيلابل_موديلس": "langchain_nvidia_ai_endpoints.llm.NVIDIA.get_available_models",
    "لانجتشين_نفيديا_ي_يندبوينتس_لم_نفيديا_موديل_بوست_ينيت": "langchain_nvidia_ai_endpoints.llm.NVIDIA.model_post_init",
    "لانجتشين_نفيديا_ي_يندبوينتس_يمبيدينجس_نفيديا_يمبيدينجس": "langchain_nvidia_ai_endpoints.embeddings.NVIDIAEmbeddings",
    "لانجتشين_نفيديا_ي_يندبوينتس_يمبيدينجس_نفيديا_يمبيدينجس_ايمبيد_دوكومينتس": "langchain_nvidia_ai_endpoints.embeddings.NVIDIAEmbeddings.aembed_documents",
    "لانجتشين_نفيديا_ي_يندبوينتس_يمبيدينجس_نفيديا_يمبيدينجس_ايمبيد_كويري": "langchain_nvidia_ai_endpoints.embeddings.NVIDIAEmbeddings.aembed_query",
    "لانجتشين_نفيديا_ي_يندبوينتس_يمبيدينجس_نفيديا_يمبيدينجس_جلب_افيلابل_موديلس": "langchain_nvidia_ai_endpoints.embeddings.NVIDIAEmbeddings.get_available_models",
    "لانجتشين_نفيديا_ي_يندبوينتس_يمبيدينجس_نفيديا_يمبيدينجس_موديل_بوست_ينيت": "langchain_nvidia_ai_endpoints.embeddings.NVIDIAEmbeddings.model_post_init",
    "لانجتشين_نفيديا_ي_يندبوينتس_يمبيدينجس_نفيديا_يمبيدينجس_يمبيد_دوكومينتس": "langchain_nvidia_ai_endpoints.embeddings.NVIDIAEmbeddings.embed_documents",
    "لانجتشين_نفيديا_ي_يندبوينتس_يمبيدينجس_نفيديا_يمبيدينجس_يمبيد_كويري": "langchain_nvidia_ai_endpoints.embeddings.NVIDIAEmbeddings.embed_query",
}

LANGCHAIN_NVIDIA_AI_ENDPOINTS_CONSTS = {
}

IMPORT_MODULES = ['langchain_nvidia_ai_endpoints', 'langchain_nvidia_ai_endpoints.callbacks', 'langchain_nvidia_ai_endpoints.chat_models', 'langchain_nvidia_ai_endpoints.chat_models_dynamo', 'langchain_nvidia_ai_endpoints.decorators', 'langchain_nvidia_ai_endpoints.embeddings', 'langchain_nvidia_ai_endpoints.llm', 'langchain_nvidia_ai_endpoints.reranking', 'langchain_nvidia_ai_endpoints.retrievers']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_nvidia_ai_endpoints)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_NVIDIA_AI_ENDPOINTS_HELP = [
    "# langchain_nvidia_ai_endpoints - مكتبة langchain_nvidia_ai_endpoints للغة APL",
]

_LANGCHAIN_NVIDIA_AI_ENDPOINTS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_nvidia_ai_endpoints_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_NVIDIA_AI_ENDPOINTS_CONSTS:
        return LANGCHAIN_NVIDIA_AI_ENDPOINTS_CONSTS[word]
    if word in LANGCHAIN_NVIDIA_AI_ENDPOINTS_FUNCS:
        return LANGCHAIN_NVIDIA_AI_ENDPOINTS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_NVIDIA_AI_ENDPOINTS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_NVIDIA_AI_ENDPOINTS_TOKEN.sub(_langchain_nvidia_ai_endpoints_replace, text)
