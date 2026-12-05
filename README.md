# مكتبة onnx_asr للغة APL

مكتبة onnx_asr للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `onnx_asr`.

## التثبيت

```
عمار مكتبة تحميل onnx_asr
```

أو من داخل مشروعك:

```apl
استورد onnx_asr
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `onnx_asr`، فلازم تكون متسطبة:

```
pip install onnx-asr
```

## الكلمات اللي بتضيفها

**106 عنصراً عربياً** (الدوال: 101، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ونكس_اسر_ادابتيرس_اسر_ادابتير` | `onnx_asr.adapters.AsrAdapter` | دالة |
| `ونكس_اسر_ادابتيرس_اسر_ادابتير_ريكوجنيز` | `onnx_asr.adapters.AsrAdapter.recognize` | دالة |
| `ونكس_اسر_ادابتيرس_اسر_ادابتير_ويث_فاد` | `onnx_asr.adapters.AsrAdapter.with_vad` | دالة |
| `ونكس_اسر_ادابتيرس_تيميستامبيد_ريسولتس_اسر_ادابتير` | `onnx_asr.adapters.TimestampedResultsAsrAdapter` | دالة |
| `ونكس_اسر_ادابتيرس_تيميستامبيد_سيجمينت_ريسولتس_اسر_ادابتير` | `onnx_asr.adapters.TimestampedSegmentResultsAsrAdapter` | دالة |
| `ونكس_اسر_ادابتيرس_ريكوجنيز_خيارات` | `onnx_asr.adapters.RecognizeOptions` | دالة |
| `ونكس_اسر_ادابتيرس_سي_ادابتير` | `onnx_asr.adapters.SeAdapter` | دالة |
| `ونكس_اسر_ادابتيرس_سي_ادابتير_يمبيدينج` | `onnx_asr.adapters.SeAdapter.embedding` | دالة |
| `ونكس_اسر_ادابتيرس_سيجمينت_ريسولتس_اسر_ادابتير` | `onnx_asr.adapters.SegmentResultsAsrAdapter` | دالة |
| `ونكس_اسر_ادابتيرس_سيجمينت_ريسولتس_اسر_ادابتير_ويث_تيميستامبس` | `onnx_asr.adapters.SegmentResultsAsrAdapter.with_timestamps` | دالة |
| `ونكس_اسر_ادابتيرس_فاد_خيارات` | `onnx_asr.adapters.VadOptions` | دالة |
| `ونكس_اسر_ادابتيرس_نص_ريسولتس_اسر_ادابتير` | `onnx_asr.adapters.TextResultsAsrAdapter` | دالة |
| `ونكس_اسر_ادابتيرس_نص_ريسولتس_اسر_ادابتير_ويث_تيميستامبس` | `onnx_asr.adapters.TextResultsAsrAdapter.with_timestamps` | دالة |
| `ونكس_اسر_اسر_أساس_اسر` | `onnx_asr.asr.BaseAsr` | دالة |
| `ونكس_اسر_اسر_اسر` | `onnx_asr.asr.Asr` | دالة |
| `ونكس_اسر_اسر_اسر_إعداد` | `onnx_asr.asr.AsrConfig` | دالة |
| `ونكس_اسر_اسر_اسر_ريكوجنيز_باتش` | `onnx_asr.asr.Asr.recognize_batch` | دالة |
| `ونكس_اسر_اسر_بريبروسيسور` | `onnx_asr.asr.Preprocessor` | دالة |
| `ونكس_اسر_اسر_تيميستامبيد_نتيجة` | `onnx_asr.asr.TimestampedResult` | دالة |
| `ونكس_اسر_بريبروسيسورس_بريبروسيسور_كونكورينت_بريبروسيسور` | `onnx_asr.preprocessors.preprocessor.ConcurrentPreprocessor` | دالة |
| `ونكس_اسر_بريبروسيسورس_بريبروسيسور_ونكس_بريبروسيسور` | `onnx_asr.preprocessors.preprocessor.OnnxPreprocessor` | دالة |
| `ونكس_اسر_بريبروسيسورس_بريبروسيسور_يدينتيتي_بريبروسيسور` | `onnx_asr.preprocessors.preprocessor.IdentityPreprocessor` | دالة |
| `ونكس_اسر_بريبروسيسورس_ريسامبلير_ريسامبلير` | `onnx_asr.preprocessors.resampler.Resampler` | دالة |
| `ونكس_اسر_بريبروسيسورس_نومبي_بريبروسيسور_جيجام_بريبروسيسور_نومبي` | `onnx_asr.preprocessors.numpy_preprocessor.GigaamPreprocessorNumpy` | دالة |
| `ونكس_اسر_بريبروسيسورس_نومبي_بريبروسيسور_كالدي_بريبروسيسور_نومبي` | `onnx_asr.preprocessors.numpy_preprocessor.KaldiPreprocessorNumpy` | دالة |
| `ونكس_اسر_بريبروسيسورس_نومبي_بريبروسيسور_نيمو_بريبروسيسور_نومبي` | `onnx_asr.preprocessors.numpy_preprocessor.NemoPreprocessorNumpy` | دالة |
| `ونكس_اسر_بريبروسيسورس_نومبي_بريبروسيسور_وهيسبير_بريبروسيسور_نومبي` | `onnx_asr.preprocessors.numpy_preprocessor.WhisperPreprocessorNumpy` | دالة |
| `ونكس_اسر_ريسولفير_ريسولفير` | `onnx_asr.resolver.Resolver` | دالة |
| `ونكس_اسر_ريسولفير_ريسولفير_ريسولف_إعداد` | `onnx_asr.resolver.Resolver.resolve_config` | دالة |
| `ونكس_اسر_ريسولفير_ريسولفير_ريسولف_موديل` | `onnx_asr.resolver.Resolver.resolve_model` | دالة |
| `ونكس_اسر_سي_سبيكير_يمبيدينج` | `onnx_asr.se.SpeakerEmbedding` | دالة |
| `ونكس_اسر_سي_سبيكير_يمبيدينج_يمبيدينج` | `onnx_asr.se.SpeakerEmbedding.embedding` | دالة |
| `ونكس_اسر_فاد_أساس_فاد` | `onnx_asr.vad.BaseVad` | دالة |
| `ونكس_اسر_فاد_أساس_فاد_ريكوجنيز_باتش` | `onnx_asr.vad.BaseVad.recognize_batch` | دالة |
| `ونكس_اسر_فاد_أساس_فاد_سيجمينت_باتش` | `onnx_asr.vad.BaseVad.segment_batch` | دالة |
| `ونكس_اسر_فاد_تيميستامبيد_سيجمينت_نتيجة` | `onnx_asr.vad.TimestampedSegmentResult` | دالة |
| `ونكس_اسر_فاد_سيجمينت_نتيجة` | `onnx_asr.vad.SegmentResult` | دالة |
| `ونكس_اسر_فاد_فاد` | `onnx_asr.vad.Vad` | دالة |
| `ونكس_اسر_فاد_فاد_ريكوجنيز_باتش` | `onnx_asr.vad.Vad.recognize_batch` | دالة |
| `ونكس_اسر_كلي_بارس_ارجس` | `onnx_asr.cli.parse_args` | دالة |
| `ونكس_اسر_كلي_شغّل` | `onnx_asr.cli.run` | دالة |
| `ونكس_اسر_كلي_مين` | `onnx_asr.cli.main` | دالة |
| `ونكس_اسر_لودير_إنشاء_اسر_ريسولفير` | `onnx_asr.loader.create_asr_resolver` | دالة |
| `ونكس_اسر_لودير_إنشاء_سي_ريسولفير` | `onnx_asr.loader.create_se_resolver` | دالة |
| `ونكس_اسر_لودير_إنشاء_فاد_ريسولفير` | `onnx_asr.loader.create_vad_resolver` | دالة |
| `ونكس_اسر_لودير_بريبروسيسور_رونتيم_إعداد` | `onnx_asr.loader.PreprocessorRuntimeConfig` | دالة |
| `ونكس_اسر_لودير_حمّل_فاد` | `onnx_asr.loader.load_vad` | دالة |
| `ونكس_اسر_لودير_حمّل_موديل` | `onnx_asr.loader.load_model` | دالة |
| `ونكس_اسر_لودير_ماناجير` | `onnx_asr.loader.Manager` | دالة |
| `ونكس_اسر_لودير_ماناجير_إنشاء_اسر` | `onnx_asr.loader.Manager.create_asr` | دالة |
| `ونكس_اسر_لودير_ماناجير_إنشاء_سي` | `onnx_asr.loader.Manager.create_se` | دالة |
| `ونكس_اسر_لودير_ماناجير_إنشاء_فاد` | `onnx_asr.loader.Manager.create_vad` | دالة |
| `ونكس_اسر_موديلس_بيانوت_بي_انوت_فاد` | `onnx_asr.models.pyannote.PyAnnoteVad` | دالة |
| `ونكس_اسر_موديلس_بيانوت_بي_انوت_فاد_سيجمينت_باتش` | `onnx_asr.models.pyannote.PyAnnoteVad.segment_batch` | دالة |
| `ونكس_اسر_موديلس_تون_T_واحد_كتك` | `onnx_asr.models.tone.TOneCtc` | دالة |
| `ونكس_اسر_موديلس_جيجام_جيجام_V_2_رنت` | `onnx_asr.models.gigaam.GigaamV2Rnnt` | دالة |
| `ونكس_اسر_موديلس_جيجام_جيجام_V_2_كتك` | `onnx_asr.models.gigaam.GigaamV2Ctc` | دالة |
| `ونكس_اسر_موديلس_جيجام_جيجام_V_3_E_2_ي_رنت` | `onnx_asr.models.gigaam.GigaamV3E2eRnnt` | دالة |
| `ونكس_اسر_موديلس_جيجام_جيجام_V_3_E_2_ي_كتك` | `onnx_asr.models.gigaam.GigaamV3E2eCtc` | دالة |
| `ونكس_اسر_موديلس_جيجام_جيجام_مولتيلينجوال_كتك` | `onnx_asr.models.gigaam.GigaamMultilingualCtc` | دالة |
| `ونكس_اسر_موديلس_سيليرو_سيليرو_فاد` | `onnx_asr.models.silero.SileroVad` | دالة |
| `ونكس_اسر_موديلس_سيليرو_سيليرو_فاد_سيجمينت_باتش` | `onnx_asr.models.silero.SileroVad.segment_batch` | دالة |
| `ونكس_اسر_موديلس_كالدي_كالدي_ترانسدوسير` | `onnx_asr.models.kaldi.KaldiTransducer` | دالة |
| `ونكس_اسر_موديلس_نيمو_نيمو_كونفورمير_AED` | `onnx_asr.models.nemo.NemoConformerAED` | دالة |
| `ونكس_اسر_موديلس_نيمو_نيمو_كونفورمير_تدت` | `onnx_asr.models.nemo.NemoConformerTdt` | دالة |
| `ونكس_اسر_موديلس_نيمو_نيمو_كونفورمير_رنت` | `onnx_asr.models.nemo.NemoConformerRnnt` | دالة |
| `ونكس_اسر_موديلس_نيمو_نيمو_كونفورمير_كتك` | `onnx_asr.models.nemo.NemoConformerCtc` | دالة |
| `ونكس_اسر_موديلس_وهيسبير_بايتات_إلى_ونيكود` | `onnx_asr.models.whisper.bytes_to_unicode` | دالة |
| `ونكس_اسر_موديلس_وهيسبير_وهيسبير_هف` | `onnx_asr.models.whisper.WhisperHf` | دالة |
| `ونكس_اسر_موديلس_وهيسبير_وهيسبير_ورت` | `onnx_asr.models.whisper.WhisperOrt` | دالة |
| `ونكس_اسر_موديلس_ويسبيكير_ويسبيكير_يمبيدينجس` | `onnx_asr.models.wespeaker.WespeakerEmbeddings` | دالة |
| `ونكس_اسر_موديلس_ويسبيكير_ويسبيكير_يمبيدينجس_يمبيدينج` | `onnx_asr.models.wespeaker.WespeakerEmbeddings.embedding` | دالة |
| `ونكس_اسر_وتيلس_اقرأ_واف` | `onnx_asr.utils.read_wav` | دالة |
| `ونكس_اسر_وتيلس_اقرأ_واف_فيليس` | `onnx_asr.utils.read_wav_files` | دالة |
| `ونكس_اسر_وتيلس_اوديو_لودينج_خطأ` | `onnx_asr.utils.AudioLoadingError` | دالة |
| `ونكس_اسر_وتيلس_حشو_قائمة` | `onnx_asr.utils.pad_list` | دالة |
| `ونكس_اسر_وتيلس_ديفيرينت_عينة_راتيس_خطأ` | `onnx_asr.utils.DifferentSampleRatesError` | دالة |
| `ونكس_اسر_وتيلس_سجل_سوفتماكس` | `onnx_asr.utils.log_softmax` | دالة |
| `ونكس_اسر_وتيلس_سوبورتيد_فقط_مونو_اوديو_خطأ` | `onnx_asr.utils.SupportedOnlyMonoAudioError` | دالة |
| `ونكس_اسر_وتيلس_موديل_لودينج_خطأ` | `onnx_asr.utils.ModelLoadingError` | دالة |
| `ونكس_اسر_وتيلس_موديل_مسار_نوت_ديريكتوري_خطأ` | `onnx_asr.utils.ModelPathNotDirectoryError` | دالة |
| `ونكس_اسر_وتيلس_موديل_ملف_نوت_فاوند_خطأ` | `onnx_asr.utils.ModelFileNotFoundError` | دالة |
| `ونكس_اسر_وتيلس_موديل_نوت_سوبورتيد_خطأ` | `onnx_asr.utils.ModelNotSupportedError` | دالة |
| `ونكس_اسر_وتيلس_مور_ثان_واحد_موديل_ملف_فاوند_خطأ` | `onnx_asr.utils.MoreThanOneModelFileFoundError` | دالة |
| `ونكس_اسر_وتيلس_نو_موديل_اسم_ور_مسار_سبيسيفيد_خطأ` | `onnx_asr.utils.NoModelNameOrPathSpecifiedError` | دالة |
| `ونكس_اسر_وتيلس_هل_سوبورتيد_عينة_معدل` | `onnx_asr.utils.is_supported_sample_rate` | دالة |
| `ونكس_اسر_وتيلس_هل_صحيح_32_اري` | `onnx_asr.utils.is_int32_array` | دالة |
| `ونكس_اسر_وتيلس_هل_صحيح_64_اري` | `onnx_asr.utils.is_int64_array` | دالة |
| `ونكس_اسر_وتيلس_هل_عشري_16_اري` | `onnx_asr.utils.is_float16_array` | دالة |
| `ونكس_اسر_وتيلس_هل_عشري_32_اري` | `onnx_asr.utils.is_float32_array` | دالة |
| `ونكس_اسر_وتيلس_ورونج_بيانات_نوع_خطأ` | `onnx_asr.utils.WrongDataTypeError` | دالة |
| `ونكس_اسر_وتيلس_ورونج_عينة_معدل_خطأ` | `onnx_asr.utils.WrongSampleRateError` | دالة |
| `ونكس_اسر_وتيلس_ينفاليد_موديل_نوع_ين_إعداد_خطأ` | `onnx_asr.utils.InvalidModelTypeInConfigError` | دالة |
| `ونكس_اسر_ونكس_تينسور_رت_خيارات` | `onnx_asr.onnx.TensorRtOptions` | دالة |
| `ونكس_اسر_ونكس_تينسور_رت_خيارات_أضف_بروفيل` | `onnx_asr.onnx.TensorRtOptions.add_profile` | دالة |
| `ونكس_اسر_ونكس_تينسور_رت_خيارات_جلب_بروفيدير_ناميس` | `onnx_asr.onnx.TensorRtOptions.get_provider_names` | دالة |
| `ونكس_اسر_ونكس_تينسور_رت_خيارات_هل_لو_بريسيسيون` | `onnx_asr.onnx.TensorRtOptions.is_low_precision` | دالة |
| `ونكس_اسر_ونكس_جلب_ونكس_بروفيديرس` | `onnx_asr.onnx.get_onnx_providers` | دالة |
| `ونكس_اسر_ونكس_جلب_ونكس_ديفيك` | `onnx_asr.onnx.get_onnx_device` | دالة |
| `ونكس_اسر_ونكس_حدّث_ونكس_بروفيديرس` | `onnx_asr.onnx.update_onnx_providers` | دالة |
| `ونكس_اسر_ونكس_ونكس_سيسيون_خيارات` | `onnx_asr.onnx.OnnxSessionOptions` | دالة |
| `ونكس_اسر_فاد_أساس_فاد_INF` | `onnx_asr.vad.BaseVad.INF` | ثابت |
| `ونكس_اسر_موديلس_بيانوت_بي_انوت_فاد_ريسيبتيف_FIELD` | `onnx_asr.models.pyannote.PyAnnoteVad.RECEPTIVE_FIELD` | ثابت |
| `ونكس_اسر_موديلس_بيانوت_بي_انوت_فاد_ستريد` | `onnx_asr.models.pyannote.PyAnnoteVad.STRIDE` | ثابت |
| `ونكس_اسر_موديلس_جيجام_جيجام_V_2_رنت_PRED_هيدين` | `onnx_asr.models.gigaam.GigaamV2Rnnt.PRED_HIDDEN` | ثابت |
| `ونكس_اسر_موديلس_كالدي_كالدي_ترانسدوسير_كونتيكست_SIZE` | `onnx_asr.models.kaldi.KaldiTransducer.CONTEXT_SIZE` | ثابت |
