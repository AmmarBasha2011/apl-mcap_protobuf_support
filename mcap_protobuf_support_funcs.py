"""مولّد تلقائياً — مكتبة mcap_protobuf_support لـ APL.

مكتبة mcap_protobuf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mcap_protobuf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MCAP_PROTOBUF_SUPPORT_FUNCS = {
    "مكاب_بروتوبوف_ديكودير_ديكودير": "mcap_protobuf.decoder.Decoder",
    "مكاب_بروتوبوف_ديكودير_ديكودير_ديكود": "mcap_protobuf.decoder.Decoder.decode",
    "مكاب_بروتوبوف_ديكودير_ديكودير_فاكتوري": "mcap_protobuf.decoder.DecoderFactory",
    "مكاب_بروتوبوف_ديكودير_ديكودير_فاكتوري_ديكودير_فور": "mcap_protobuf.decoder.DecoderFactory.decoder_for",
    "مكاب_بروتوبوف_ديكودير_مكاب_بروتوبوف_ديكود_خطأ": "mcap_protobuf.decoder.McapProtobufDecodeError",
    "مكاب_بروتوبوف_ريدير_اقرأ_بروتوبوف_ميساجيس": "mcap_protobuf.reader.read_protobuf_messages",
    "مكاب_بروتوبوف_ريدير_مكاب_بروتوبوف_ميساج": "mcap_protobuf.reader.McapProtobufMessage",
    "مكاب_بروتوبوف_ستشيما_بويلد_ملف_ديسكريبتور_ضبط": "mcap_protobuf.schema.build_file_descriptor_set",
    "مكاب_بروتوبوف_ستشيما_ريجيستير_ستشيما": "mcap_protobuf.schema.register_schema",
    "مكاب_بروتوبوف_وريتير_وريتير": "mcap_protobuf.writer.Writer",
    "مكاب_بروتوبوف_وريتير_وريتير_أضف_اتاتشمينت": "mcap_protobuf.writer.Writer.add_attachment",
    "مكاب_بروتوبوف_وريتير_وريتير_أضف_ميتاداتا": "mcap_protobuf.writer.Writer.add_metadata",
    "مكاب_بروتوبوف_وريتير_وريتير_اكتب_ميساج": "mcap_protobuf.writer.Writer.write_message",
    "مكاب_بروتوبوف_وريتير_وريتير_فينيش": "mcap_protobuf.writer.Writer.finish",
}

MCAP_PROTOBUF_SUPPORT_CONSTS = {
    "مكاب_بروتوبوف_وريتير_MCAP_ليبراري_يدينتيفير": "mcap_protobuf.writer.MCAP_LIBRARY_IDENTIFIER",
}

IMPORT_MODULES = ['mcap_protobuf', 'mcap_protobuf.decoder', 'mcap_protobuf.reader', 'mcap_protobuf.schema', 'mcap_protobuf.writer']
IMPORT_CHECK = r"(?<![\w.])(?:mcap_protobuf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MCAP_PROTOBUF_SUPPORT_HELP = [
    "# mcap_protobuf_support - مكتبة mcap_protobuf للغة APL",
]

_MCAP_PROTOBUF_SUPPORT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mcap_protobuf_support_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MCAP_PROTOBUF_SUPPORT_CONSTS:
        return MCAP_PROTOBUF_SUPPORT_CONSTS[word]
    if word in MCAP_PROTOBUF_SUPPORT_FUNCS:
        return MCAP_PROTOBUF_SUPPORT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MCAP_PROTOBUF_SUPPORT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MCAP_PROTOBUF_SUPPORT_TOKEN.sub(_mcap_protobuf_support_replace, text)
