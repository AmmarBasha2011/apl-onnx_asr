"""مولّد تلقائياً — مكتبة onnx_asr لـ APL.

مكتبة onnx_asr للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية onnx_asr، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ONNX_ASR_FUNCS = {
    "ونكس_اسر_ادابتيرس_اسر_ادابتير": "onnx_asr.adapters.AsrAdapter",
    "ونكس_اسر_ادابتيرس_اسر_ادابتير_ريكوجنيز": "onnx_asr.adapters.AsrAdapter.recognize",
    "ونكس_اسر_ادابتيرس_اسر_ادابتير_ويث_فاد": "onnx_asr.adapters.AsrAdapter.with_vad",
    "ونكس_اسر_ادابتيرس_تيميستامبيد_ريسولتس_اسر_ادابتير": "onnx_asr.adapters.TimestampedResultsAsrAdapter",
    "ونكس_اسر_ادابتيرس_تيميستامبيد_سيجمينت_ريسولتس_اسر_ادابتير": "onnx_asr.adapters.TimestampedSegmentResultsAsrAdapter",
    "ونكس_اسر_ادابتيرس_ريكوجنيز_خيارات": "onnx_asr.adapters.RecognizeOptions",
    "ونكس_اسر_ادابتيرس_سي_ادابتير": "onnx_asr.adapters.SeAdapter",
    "ونكس_اسر_ادابتيرس_سي_ادابتير_يمبيدينج": "onnx_asr.adapters.SeAdapter.embedding",
    "ونكس_اسر_ادابتيرس_سيجمينت_ريسولتس_اسر_ادابتير": "onnx_asr.adapters.SegmentResultsAsrAdapter",
    "ونكس_اسر_ادابتيرس_سيجمينت_ريسولتس_اسر_ادابتير_ويث_تيميستامبس": "onnx_asr.adapters.SegmentResultsAsrAdapter.with_timestamps",
    "ونكس_اسر_ادابتيرس_فاد_خيارات": "onnx_asr.adapters.VadOptions",
    "ونكس_اسر_ادابتيرس_نص_ريسولتس_اسر_ادابتير": "onnx_asr.adapters.TextResultsAsrAdapter",
    "ونكس_اسر_ادابتيرس_نص_ريسولتس_اسر_ادابتير_ويث_تيميستامبس": "onnx_asr.adapters.TextResultsAsrAdapter.with_timestamps",
    "ونكس_اسر_اسر_أساس_اسر": "onnx_asr.asr.BaseAsr",
    "ونكس_اسر_اسر_اسر": "onnx_asr.asr.Asr",
    "ونكس_اسر_اسر_اسر_إعداد": "onnx_asr.asr.AsrConfig",
    "ونكس_اسر_اسر_اسر_ريكوجنيز_باتش": "onnx_asr.asr.Asr.recognize_batch",
    "ونكس_اسر_اسر_بريبروسيسور": "onnx_asr.asr.Preprocessor",
    "ونكس_اسر_اسر_تيميستامبيد_نتيجة": "onnx_asr.asr.TimestampedResult",
    "ونكس_اسر_بريبروسيسورس_بريبروسيسور_كونكورينت_بريبروسيسور": "onnx_asr.preprocessors.preprocessor.ConcurrentPreprocessor",
    "ونكس_اسر_بريبروسيسورس_بريبروسيسور_ونكس_بريبروسيسور": "onnx_asr.preprocessors.preprocessor.OnnxPreprocessor",
    "ونكس_اسر_بريبروسيسورس_بريبروسيسور_يدينتيتي_بريبروسيسور": "onnx_asr.preprocessors.preprocessor.IdentityPreprocessor",
    "ونكس_اسر_بريبروسيسورس_ريسامبلير_ريسامبلير": "onnx_asr.preprocessors.resampler.Resampler",
    "ونكس_اسر_بريبروسيسورس_نومبي_بريبروسيسور_جيجام_بريبروسيسور_نومبي": "onnx_asr.preprocessors.numpy_preprocessor.GigaamPreprocessorNumpy",
    "ونكس_اسر_بريبروسيسورس_نومبي_بريبروسيسور_كالدي_بريبروسيسور_نومبي": "onnx_asr.preprocessors.numpy_preprocessor.KaldiPreprocessorNumpy",
    "ونكس_اسر_بريبروسيسورس_نومبي_بريبروسيسور_نيمو_بريبروسيسور_نومبي": "onnx_asr.preprocessors.numpy_preprocessor.NemoPreprocessorNumpy",
    "ونكس_اسر_بريبروسيسورس_نومبي_بريبروسيسور_وهيسبير_بريبروسيسور_نومبي": "onnx_asr.preprocessors.numpy_preprocessor.WhisperPreprocessorNumpy",
    "ونكس_اسر_ريسولفير_ريسولفير": "onnx_asr.resolver.Resolver",
    "ونكس_اسر_ريسولفير_ريسولفير_ريسولف_إعداد": "onnx_asr.resolver.Resolver.resolve_config",
    "ونكس_اسر_ريسولفير_ريسولفير_ريسولف_موديل": "onnx_asr.resolver.Resolver.resolve_model",
    "ونكس_اسر_سي_سبيكير_يمبيدينج": "onnx_asr.se.SpeakerEmbedding",
    "ونكس_اسر_سي_سبيكير_يمبيدينج_يمبيدينج": "onnx_asr.se.SpeakerEmbedding.embedding",
    "ونكس_اسر_فاد_أساس_فاد": "onnx_asr.vad.BaseVad",
    "ونكس_اسر_فاد_أساس_فاد_ريكوجنيز_باتش": "onnx_asr.vad.BaseVad.recognize_batch",
    "ونكس_اسر_فاد_أساس_فاد_سيجمينت_باتش": "onnx_asr.vad.BaseVad.segment_batch",
    "ونكس_اسر_فاد_تيميستامبيد_سيجمينت_نتيجة": "onnx_asr.vad.TimestampedSegmentResult",
    "ونكس_اسر_فاد_سيجمينت_نتيجة": "onnx_asr.vad.SegmentResult",
    "ونكس_اسر_فاد_فاد": "onnx_asr.vad.Vad",
    "ونكس_اسر_فاد_فاد_ريكوجنيز_باتش": "onnx_asr.vad.Vad.recognize_batch",
    "ونكس_اسر_كلي_بارس_ارجس": "onnx_asr.cli.parse_args",
    "ونكس_اسر_كلي_شغّل": "onnx_asr.cli.run",
    "ونكس_اسر_كلي_مين": "onnx_asr.cli.main",
    "ونكس_اسر_لودير_إنشاء_اسر_ريسولفير": "onnx_asr.loader.create_asr_resolver",
    "ونكس_اسر_لودير_إنشاء_سي_ريسولفير": "onnx_asr.loader.create_se_resolver",
    "ونكس_اسر_لودير_إنشاء_فاد_ريسولفير": "onnx_asr.loader.create_vad_resolver",
    "ونكس_اسر_لودير_بريبروسيسور_رونتيم_إعداد": "onnx_asr.loader.PreprocessorRuntimeConfig",
    "ونكس_اسر_لودير_حمّل_فاد": "onnx_asr.loader.load_vad",
    "ونكس_اسر_لودير_حمّل_موديل": "onnx_asr.loader.load_model",
    "ونكس_اسر_لودير_ماناجير": "onnx_asr.loader.Manager",
    "ونكس_اسر_لودير_ماناجير_إنشاء_اسر": "onnx_asr.loader.Manager.create_asr",
    "ونكس_اسر_لودير_ماناجير_إنشاء_سي": "onnx_asr.loader.Manager.create_se",
    "ونكس_اسر_لودير_ماناجير_إنشاء_فاد": "onnx_asr.loader.Manager.create_vad",
    "ونكس_اسر_موديلس_بيانوت_بي_انوت_فاد": "onnx_asr.models.pyannote.PyAnnoteVad",
    "ونكس_اسر_موديلس_بيانوت_بي_انوت_فاد_سيجمينت_باتش": "onnx_asr.models.pyannote.PyAnnoteVad.segment_batch",
    "ونكس_اسر_موديلس_تون_T_واحد_كتك": "onnx_asr.models.tone.TOneCtc",
    "ونكس_اسر_موديلس_جيجام_جيجام_V_2_رنت": "onnx_asr.models.gigaam.GigaamV2Rnnt",
    "ونكس_اسر_موديلس_جيجام_جيجام_V_2_كتك": "onnx_asr.models.gigaam.GigaamV2Ctc",
    "ونكس_اسر_موديلس_جيجام_جيجام_V_3_E_2_ي_رنت": "onnx_asr.models.gigaam.GigaamV3E2eRnnt",
    "ونكس_اسر_موديلس_جيجام_جيجام_V_3_E_2_ي_كتك": "onnx_asr.models.gigaam.GigaamV3E2eCtc",
    "ونكس_اسر_موديلس_جيجام_جيجام_مولتيلينجوال_كتك": "onnx_asr.models.gigaam.GigaamMultilingualCtc",
    "ونكس_اسر_موديلس_سيليرو_سيليرو_فاد": "onnx_asr.models.silero.SileroVad",
    "ونكس_اسر_موديلس_سيليرو_سيليرو_فاد_سيجمينت_باتش": "onnx_asr.models.silero.SileroVad.segment_batch",
    "ونكس_اسر_موديلس_كالدي_كالدي_ترانسدوسير": "onnx_asr.models.kaldi.KaldiTransducer",
    "ونكس_اسر_موديلس_نيمو_نيمو_كونفورمير_AED": "onnx_asr.models.nemo.NemoConformerAED",
    "ونكس_اسر_موديلس_نيمو_نيمو_كونفورمير_تدت": "onnx_asr.models.nemo.NemoConformerTdt",
    "ونكس_اسر_موديلس_نيمو_نيمو_كونفورمير_رنت": "onnx_asr.models.nemo.NemoConformerRnnt",
    "ونكس_اسر_موديلس_نيمو_نيمو_كونفورمير_كتك": "onnx_asr.models.nemo.NemoConformerCtc",
    "ونكس_اسر_موديلس_وهيسبير_بايتات_إلى_ونيكود": "onnx_asr.models.whisper.bytes_to_unicode",
    "ونكس_اسر_موديلس_وهيسبير_وهيسبير_هف": "onnx_asr.models.whisper.WhisperHf",
    "ونكس_اسر_موديلس_وهيسبير_وهيسبير_ورت": "onnx_asr.models.whisper.WhisperOrt",
    "ونكس_اسر_موديلس_ويسبيكير_ويسبيكير_يمبيدينجس": "onnx_asr.models.wespeaker.WespeakerEmbeddings",
    "ونكس_اسر_موديلس_ويسبيكير_ويسبيكير_يمبيدينجس_يمبيدينج": "onnx_asr.models.wespeaker.WespeakerEmbeddings.embedding",
    "ونكس_اسر_وتيلس_اقرأ_واف": "onnx_asr.utils.read_wav",
    "ونكس_اسر_وتيلس_اقرأ_واف_فيليس": "onnx_asr.utils.read_wav_files",
    "ونكس_اسر_وتيلس_اوديو_لودينج_خطأ": "onnx_asr.utils.AudioLoadingError",
    "ونكس_اسر_وتيلس_حشو_قائمة": "onnx_asr.utils.pad_list",
    "ونكس_اسر_وتيلس_ديفيرينت_عينة_راتيس_خطأ": "onnx_asr.utils.DifferentSampleRatesError",
    "ونكس_اسر_وتيلس_سجل_سوفتماكس": "onnx_asr.utils.log_softmax",
    "ونكس_اسر_وتيلس_سوبورتيد_فقط_مونو_اوديو_خطأ": "onnx_asr.utils.SupportedOnlyMonoAudioError",
    "ونكس_اسر_وتيلس_موديل_لودينج_خطأ": "onnx_asr.utils.ModelLoadingError",
    "ونكس_اسر_وتيلس_موديل_مسار_نوت_ديريكتوري_خطأ": "onnx_asr.utils.ModelPathNotDirectoryError",
    "ونكس_اسر_وتيلس_موديل_ملف_نوت_فاوند_خطأ": "onnx_asr.utils.ModelFileNotFoundError",
    "ونكس_اسر_وتيلس_موديل_نوت_سوبورتيد_خطأ": "onnx_asr.utils.ModelNotSupportedError",
    "ونكس_اسر_وتيلس_مور_ثان_واحد_موديل_ملف_فاوند_خطأ": "onnx_asr.utils.MoreThanOneModelFileFoundError",
    "ونكس_اسر_وتيلس_نو_موديل_اسم_ور_مسار_سبيسيفيد_خطأ": "onnx_asr.utils.NoModelNameOrPathSpecifiedError",
    "ونكس_اسر_وتيلس_هل_سوبورتيد_عينة_معدل": "onnx_asr.utils.is_supported_sample_rate",
    "ونكس_اسر_وتيلس_هل_صحيح_32_اري": "onnx_asr.utils.is_int32_array",
    "ونكس_اسر_وتيلس_هل_صحيح_64_اري": "onnx_asr.utils.is_int64_array",
    "ونكس_اسر_وتيلس_هل_عشري_16_اري": "onnx_asr.utils.is_float16_array",
    "ونكس_اسر_وتيلس_هل_عشري_32_اري": "onnx_asr.utils.is_float32_array",
    "ونكس_اسر_وتيلس_ورونج_بيانات_نوع_خطأ": "onnx_asr.utils.WrongDataTypeError",
    "ونكس_اسر_وتيلس_ورونج_عينة_معدل_خطأ": "onnx_asr.utils.WrongSampleRateError",
    "ونكس_اسر_وتيلس_ينفاليد_موديل_نوع_ين_إعداد_خطأ": "onnx_asr.utils.InvalidModelTypeInConfigError",
    "ونكس_اسر_ونكس_تينسور_رت_خيارات": "onnx_asr.onnx.TensorRtOptions",
    "ونكس_اسر_ونكس_تينسور_رت_خيارات_أضف_بروفيل": "onnx_asr.onnx.TensorRtOptions.add_profile",
    "ونكس_اسر_ونكس_تينسور_رت_خيارات_جلب_بروفيدير_ناميس": "onnx_asr.onnx.TensorRtOptions.get_provider_names",
    "ونكس_اسر_ونكس_تينسور_رت_خيارات_هل_لو_بريسيسيون": "onnx_asr.onnx.TensorRtOptions.is_low_precision",
    "ونكس_اسر_ونكس_جلب_ونكس_بروفيديرس": "onnx_asr.onnx.get_onnx_providers",
    "ونكس_اسر_ونكس_جلب_ونكس_ديفيك": "onnx_asr.onnx.get_onnx_device",
    "ونكس_اسر_ونكس_حدّث_ونكس_بروفيديرس": "onnx_asr.onnx.update_onnx_providers",
    "ونكس_اسر_ونكس_ونكس_سيسيون_خيارات": "onnx_asr.onnx.OnnxSessionOptions",
}

ONNX_ASR_CONSTS = {
    "ونكس_اسر_فاد_أساس_فاد_INF": "onnx_asr.vad.BaseVad.INF",
    "ونكس_اسر_موديلس_بيانوت_بي_انوت_فاد_ريسيبتيف_FIELD": "onnx_asr.models.pyannote.PyAnnoteVad.RECEPTIVE_FIELD",
    "ونكس_اسر_موديلس_بيانوت_بي_انوت_فاد_ستريد": "onnx_asr.models.pyannote.PyAnnoteVad.STRIDE",
    "ونكس_اسر_موديلس_جيجام_جيجام_V_2_رنت_PRED_هيدين": "onnx_asr.models.gigaam.GigaamV2Rnnt.PRED_HIDDEN",
    "ونكس_اسر_موديلس_كالدي_كالدي_ترانسدوسير_كونتيكست_SIZE": "onnx_asr.models.kaldi.KaldiTransducer.CONTEXT_SIZE",
}

IMPORT_MODULES = ['onnx_asr', 'onnx_asr.adapters', 'onnx_asr.asr', 'onnx_asr.cli', 'onnx_asr.loader', 'onnx_asr.models.gigaam', 'onnx_asr.models.kaldi', 'onnx_asr.models.nemo', 'onnx_asr.models.pyannote', 'onnx_asr.models.silero', 'onnx_asr.models.tone', 'onnx_asr.models.wespeaker', 'onnx_asr.models.whisper', 'onnx_asr.onnx', 'onnx_asr.preprocessors.numpy_preprocessor', 'onnx_asr.preprocessors.preprocessor', 'onnx_asr.preprocessors.resampler', 'onnx_asr.resolver', 'onnx_asr.se', 'onnx_asr.utils', 'onnx_asr.vad']
IMPORT_CHECK = r"(?<![\w.])(?:onnx_asr)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ONNX_ASR_HELP = [
    "# onnx_asr - مكتبة onnx_asr للغة APL",
]

_ONNX_ASR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _onnx_asr_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ONNX_ASR_CONSTS:
        return ONNX_ASR_CONSTS[word]
    if word in ONNX_ASR_FUNCS:
        return ONNX_ASR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ONNX_ASR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ONNX_ASR_TOKEN.sub(_onnx_asr_replace, text)
