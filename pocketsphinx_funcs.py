"""مولّد تلقائياً — مكتبة pocketsphinx لـ APL.

مكتبة pocketsphinx للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pocketsphinx، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

POCKETSPHINX_FUNCS = {
    "بوكيتسفينكس_إلى_تيكستجريد_افتح_برات": "pocketsphinx.to_textgrid.open_praat",
    "بوكيتسفينكس_إلى_تيكستجريد_جسون_إلى_تيكستجريد": "pocketsphinx.to_textgrid.json_to_textgrid",
    "بوكيتسفينكس_إلى_تيكستجريد_مين": "pocketsphinx.to_textgrid.main",
    "بوكيتسفينكس_ارج": "pocketsphinx.Arg",
    "بوكيتسفينكس_اوديو_ملف": "pocketsphinx.AudioFile",
    "بوكيتسفينكس_اوديو_ملف_إيقاف": "pocketsphinx.AudioFile.stop",
    "بوكيتسفينكس_بوكيتسفينكس": "pocketsphinx.Pocketsphinx",
    "بوكيتسفينكس_بوكيتسفينكس_بدء_وتيرانك": "pocketsphinx.Pocketsphinx.start_utterance",
    "بوكيتسفينكس_بوكيتسفينكس_بروبابيليتي": "pocketsphinx.Pocketsphinx.probability",
    "بوكيتسفينكس_بوكيتسفينكس_بيست": "pocketsphinx.Pocketsphinx.best",
    "بوكيتسفينكس_بوكيتسفينكس_ديكود": "pocketsphinx.Pocketsphinx.decode",
    "بوكيتسفينكس_بوكيتسفينكس_سكور": "pocketsphinx.Pocketsphinx.score",
    "بوكيتسفينكس_بوكيتسفينكس_سيجمينتس": "pocketsphinx.Pocketsphinx.segments",
    "بوكيتسفينكس_بوكيتسفينكس_كونفيدينك": "pocketsphinx.Pocketsphinx.confidence",
    "بوكيتسفينكس_بوكيتسفينكس_نهاية_وتيرانك": "pocketsphinx.Pocketsphinx.end_utterance",
    "بوكيتسفينكس_بوكيتسفينكس_هيبوثيسيس": "pocketsphinx.Pocketsphinx.hypothesis",
    "بوكيتسفينكس_جلب_موديل_مسار": "pocketsphinx.get_model_path",
    "بوكيتسفينكس_سيجمينتير_سبيتش_سيجمينت": "pocketsphinx.segmenter.SpeechSegment",
    "بوكيتسفينكس_سيجمينتير_سيجمينتير": "pocketsphinx.segmenter.Segmenter",
    "بوكيتسفينكس_سيجمينتير_سيجمينتير_سيجمينت": "pocketsphinx.segmenter.Segmenter.segment",
    "بوكيتسفينكس_لم_اربا_بو_LM": "pocketsphinx.lm.ArpaBoLM",
    "بوكيتسفينكس_لم_اربا_بو_LM_اقرأ_كلمة_ملف": "pocketsphinx.lm.ArpaBoLM.read_word_file",
    "بوكيتسفينكس_لم_اربا_بو_LM_اقرأ_كوربوس": "pocketsphinx.lm.ArpaBoLM.read_corpus",
    "بوكيتسفينكس_لم_اربا_بو_LM_اكتب": "pocketsphinx.lm.ArpaBoLM.write",
    "بوكيتسفينكس_لم_اربا_بو_LM_اكتب_ملف": "pocketsphinx.lm.ArpaBoLM.write_file",
    "بوكيتسفينكس_لم_اربا_بو_LM_كومبوت": "pocketsphinx.lm.ArpaBoLM.compute",
    "بوكيتسفينكس_لم_اربا_بو_LM_نورم_توكين": "pocketsphinx.lm.ArpaBoLM.norm_token",
    "بوكيتسفينكس_لم_مين": "pocketsphinx.lm.main",
    "بوكيتسفينكس_ليف_سبيتش": "pocketsphinx.LiveSpeech",
}

POCKETSPHINX_CONSTS = {
}

IMPORT_MODULES = ['pocketsphinx', 'pocketsphinx.lm', 'pocketsphinx.segmenter', 'pocketsphinx.to_textgrid']
IMPORT_CHECK = r"(?<![\w.])(?:pocketsphinx)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

POCKETSPHINX_HELP = [
    "# pocketsphinx - مكتبة pocketsphinx للغة APL",
]

_POCKETSPHINX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pocketsphinx_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in POCKETSPHINX_CONSTS:
        return POCKETSPHINX_CONSTS[word]
    if word in POCKETSPHINX_FUNCS:
        return POCKETSPHINX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def POCKETSPHINX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _POCKETSPHINX_TOKEN.sub(_pocketsphinx_replace, text)
