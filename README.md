Last updated: 2026-12-08

# مكتبة apr_detector للغة APL

مكتبة apr_detector للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `apr_detector`.

## التثبيت

```
عمار مكتبة تحميل apr_detector
```

أو من داخل مشروعك:

```apl
استورد apr_detector
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `apr_detector`، فلازم تكون متسطبة:

```
pip install apr-detector
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 39، الثوابت: 29).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد` | `apr_detector.config.config.APRConfig` | دالة |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_جلب_أدنى_أقصى_تراكت_طول` | `apr_detector.config.config.APRConfig.get_min_max_tract_length` | دالة |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_جلب_أدنى_سباسينج` | `apr_detector.config.config.APRConfig.get_min_spacing` | دالة |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_جلب_أقصى_سباسينج` | `apr_detector.config.config.APRConfig.get_max_spacing` | دالة |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_حمّل_ديفاولتس` | `apr_detector.config.config.APRConfig.load_defaults` | دالة |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_حمّل_فروم_ملف` | `apr_detector.config.config.APRConfig.load_from_file` | دالة |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_ساف_إلى_ملف` | `apr_detector.config.config.APRConfig.save_to_file` | دالة |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_فاليدات` | `apr_detector.config.config.APRConfig.validate` | دالة |
| `ابر_ديتيكتور_إعداد_إعداد_كونفيجوراتيون_خطأ` | `apr_detector.config.config.ConfigurationError` | دالة |
| `ابر_ديتيكتور_كلي_اكتب_ابر_اوتبوت` | `apr_detector.cli.write_apr_output` | دالة |
| `ابر_ديتيكتور_كلي_اكتب_ابر_كسف` | `apr_detector.cli.write_apr_csv` | دالة |
| `ابر_ديتيكتور_كلي_اكتب_بيد_اوتبوت` | `apr_detector.cli.write_bed_output` | دالة |
| `ابر_ديتيكتور_كلي_اكتب_جف_اوتبوت` | `apr_detector.cli.write_gff_output` | دالة |
| `ابر_ديتيكتور_كلي_بروسيس_فاستا_ملف` | `apr_detector.cli.process_fasta_file` | دالة |
| `ابر_ديتيكتور_كلي_سجل_شغّل_سيتينجس` | `apr_detector.cli.log_run_settings` | دالة |
| `ابر_ديتيكتور_كلي_سيتوب_تسجيل` | `apr_detector.cli.setup_logging` | دالة |
| `ابر_ديتيكتور_كلي_مين` | `apr_detector.cli.main` | دالة |
| `ابر_ديتيكتور_كور_تراكت_جد_ا_تراكتس` | `apr_detector.core.tract.find_a_tracts` | دالة |
| `ابر_ديتيكتور_كور_تراكت_جد_تراكتس_ين_مقطع` | `apr_detector.core.tract.find_tracts_in_chunk` | دالة |
| `ابر_ديتيكتور_كور_تراكت_ميرج_وفيرلابينج_تراكتس` | `apr_detector.core.tract.merge_overlapping_tracts` | دالة |
| `ابر_ديتيكتور_كور_تسلسل_اقرأ_فاستا` | `apr_detector.core.sequence.read_fasta` | دالة |
| `ابر_ديتيكتور_كور_تسلسل_بروسيس_فاستا_ريكورد` | `apr_detector.core.sequence.process_fasta_record` | دالة |
| `ابر_ديتيكتور_كور_تسلسل_فاليدات_راو_تسلسل` | `apr_detector.core.sequence.validate_raw_sequence` | دالة |
| `ابر_ديتيكتور_كور_ديتيكتور_بروسيس_جمّع` | `apr_detector.core.detector.process_group` | دالة |
| `ابر_ديتيكتور_كور_ديتيكتور_ديتيكت_ابرس` | `apr_detector.core.detector.detect_aprs` | دالة |
| `ابر_ديتيكتور_كور_ديتيكتور_ميرج_ابر_ريكوردس` | `apr_detector.core.detector.merge_apr_records` | دالة |
| `ابر_ديتيكتور_كور_سكورينج_REP` | `apr_detector.core.scoring.REP` | دالة |
| `ابر_ديتيكتور_كور_سكورينج_TA_ريستارت_تراكت` | `apr_detector.core.scoring.TARestartTract` | دالة |
| `ابر_ديتيكتور_كور_سكورينج_TA_ريستارت_ديتيكتور` | `apr_detector.core.scoring.TARestartDetector` | دالة |
| `ابر_ديتيكتور_كور_سكورينج_TA_ريستارت_ديتيكتور_جد_APR` | `apr_detector.core.scoring.TARestartDetector.findAPR` | دالة |
| `ابر_ديتيكتور_كور_سكورينج_TA_ريستارت_ديتيكتور_جد_ابرس` | `apr_detector.core.scoring.TARestartDetector.find_aprs` | دالة |
| `ابر_ديتيكتور_كور_سكورينج_TA_ريستارت_ديتيكتور_جلب_اتراكتس` | `apr_detector.core.scoring.TARestartDetector.getAtracts` | دالة |
| `ابر_ديتيكتور_كور_سكورينج_TA_ريستارت_ديتيكتور_جلب_عند_تراكتس` | `apr_detector.core.scoring.TARestartDetector.get_at_tracts` | دالة |
| `ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد` | `apr_detector.core.scoring.ScoringConfig` | دالة |
| `ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_فاليدات` | `apr_detector.core.scoring.ScoringConfig.validate` | دالة |
| `ابر_ديتيكتور_كور_سكورينج_صفّي_تبا_ين_سباسيرس` | `apr_detector.core.scoring.filter_tpa_in_spacers` | دالة |
| `ابر_ديتيكتور_كور_سكورينج_هل_سيميتريكال_تراكت` | `apr_detector.core.scoring.is_symmetrical_tract` | دالة |
| `ابر_ديتيكتور_كور_كومبليمينت_اعكس_كومبليمينت` | `apr_detector.core.complement.reverse_complement` | دالة |
| `ابر_ديتيكتور_كور_يكسيبتيونس_تسلسل_اناليسيس_خطأ` | `apr_detector.core.exceptions.SequenceAnalysisError` | دالة |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_MAX_TRACT_طول` | `apr_detector.config.config.APRConfig.MAX_TRACT_LENGTH` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_MERGE_APRS` | `apr_detector.config.config.APRConfig.MERGE_APRS` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_MIN_NT_IN_TRACT` | `apr_detector.config.config.APRConfig.MIN_NT_IN_TRACT` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_MIN_NUM_تراكتس` | `apr_detector.config.config.APRConfig.MIN_NUM_TRACTS` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_MODEL_NAME` | `apr_detector.config.config.APRConfig.MODEL_NAME` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_PITCH` | `apr_detector.config.config.APRConfig.PITCH` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_WRITE_BED` | `apr_detector.config.config.APRConfig.WRITE_BED` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_WRITE_CSV` | `apr_detector.config.config.APRConfig.WRITE_CSV` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_WRITE_GFF` | `apr_detector.config.config.APRConfig.WRITE_GFF` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_WRITE_تراكتس_CSV` | `apr_detector.config.config.APRConfig.WRITE_TRACTS_CSV` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_WRITE_تراكتس_TSV` | `apr_detector.config.config.APRConfig.WRITE_TRACTS_TSV` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_WRITE_سوماري` | `apr_detector.config.config.APRConfig.WRITE_SUMMARY` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_ديتيكتيون_MODE` | `apr_detector.config.config.APRConfig.DETECTION_MODE` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_سباسينج_نافذة` | `apr_detector.config.config.APRConfig.SPACING_WINDOW` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_ستراند_سيليكتيون` | `apr_detector.config.config.APRConfig.STRAND_SELECTION` | ثابت |
| `ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_هاندل_امبيجواوس` | `apr_detector.config.config.APRConfig.HANDLE_AMBIGUOUS` | ثابت |
| `ابر_ديتيكتور_كلي_اوثور_كونتاكتس` | `apr_detector.cli.AUTHOR_CONTACTS` | ثابت |
| `ابر_ديتيكتور_كلي_اوثورس` | `apr_detector.cli.AUTHORS` | ثابت |
| `ابر_ديتيكتور_كور_تسلسل_MIN_سيكوينسيس_FOR_باراليل` | `apr_detector.core.sequence.MIN_SEQUENCES_FOR_PARALLEL` | ثابت |
| `ابر_ديتيكتور_كور_ديتيكتور_MIN_تراكتس_FOR_باراليل` | `apr_detector.core.detector.MIN_TRACTS_FOR_PARALLEL` | ثابت |
| `ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_ALLOW_TA_IN_تراكتس` | `apr_detector.core.scoring.ScoringConfig.ALLOW_TA_IN_TRACTS` | ثابت |
| `ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_MAX_TPA_PER_سباسير` | `apr_detector.core.scoring.ScoringConfig.MAX_TPA_PER_SPACER` | ثابت |
| `ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_MIN_A_MINUS_T` | `apr_detector.core.scoring.ScoringConfig.MIN_A_MINUS_T` | ثابت |
| `ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_PHASE_EPS` | `apr_detector.core.scoring.ScoringConfig.PHASE_EPS` | ثابت |
| `ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_TA_ريستارت_MODE` | `apr_detector.core.scoring.ScoringConfig.TA_RESTART_MODE` | ثابت |
| `ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_استثناء_TPA_IN_سباسيرس` | `apr_detector.core.scoring.ScoringConfig.EXCLUDE_TPA_IN_SPACERS` | ثابت |
| `ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_استثناء_هوموبوليمير_IN_هيتيرو` | `apr_detector.core.scoring.ScoringConfig.EXCLUDE_HOMOPOLYMER_IN_HETERO` | ثابت |
| `ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_سيميتري_MODE` | `apr_detector.core.scoring.ScoringConfig.SYMMETRY_MODE` | ثابت |
| `ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_ينابل_TA_ريستارت` | `apr_detector.core.scoring.ScoringConfig.ENABLE_TA_RESTART` | ثابت |
