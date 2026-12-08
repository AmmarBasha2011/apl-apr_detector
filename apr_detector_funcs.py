"""مولّد تلقائياً — مكتبة apr_detector لـ APL.

مكتبة apr_detector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apr_detector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APR_DETECTOR_FUNCS = {
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد": "apr_detector.config.config.APRConfig",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_جلب_أدنى_أقصى_تراكت_طول": "apr_detector.config.config.APRConfig.get_min_max_tract_length",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_جلب_أدنى_سباسينج": "apr_detector.config.config.APRConfig.get_min_spacing",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_جلب_أقصى_سباسينج": "apr_detector.config.config.APRConfig.get_max_spacing",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_حمّل_ديفاولتس": "apr_detector.config.config.APRConfig.load_defaults",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_حمّل_فروم_ملف": "apr_detector.config.config.APRConfig.load_from_file",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_ساف_إلى_ملف": "apr_detector.config.config.APRConfig.save_to_file",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_فاليدات": "apr_detector.config.config.APRConfig.validate",
    "ابر_ديتيكتور_إعداد_إعداد_كونفيجوراتيون_خطأ": "apr_detector.config.config.ConfigurationError",
    "ابر_ديتيكتور_كلي_اكتب_ابر_اوتبوت": "apr_detector.cli.write_apr_output",
    "ابر_ديتيكتور_كلي_اكتب_ابر_كسف": "apr_detector.cli.write_apr_csv",
    "ابر_ديتيكتور_كلي_اكتب_بيد_اوتبوت": "apr_detector.cli.write_bed_output",
    "ابر_ديتيكتور_كلي_اكتب_جف_اوتبوت": "apr_detector.cli.write_gff_output",
    "ابر_ديتيكتور_كلي_بروسيس_فاستا_ملف": "apr_detector.cli.process_fasta_file",
    "ابر_ديتيكتور_كلي_سجل_شغّل_سيتينجس": "apr_detector.cli.log_run_settings",
    "ابر_ديتيكتور_كلي_سيتوب_تسجيل": "apr_detector.cli.setup_logging",
    "ابر_ديتيكتور_كلي_مين": "apr_detector.cli.main",
    "ابر_ديتيكتور_كور_تراكت_جد_ا_تراكتس": "apr_detector.core.tract.find_a_tracts",
    "ابر_ديتيكتور_كور_تراكت_جد_تراكتس_ين_مقطع": "apr_detector.core.tract.find_tracts_in_chunk",
    "ابر_ديتيكتور_كور_تراكت_ميرج_وفيرلابينج_تراكتس": "apr_detector.core.tract.merge_overlapping_tracts",
    "ابر_ديتيكتور_كور_تسلسل_اقرأ_فاستا": "apr_detector.core.sequence.read_fasta",
    "ابر_ديتيكتور_كور_تسلسل_بروسيس_فاستا_ريكورد": "apr_detector.core.sequence.process_fasta_record",
    "ابر_ديتيكتور_كور_تسلسل_فاليدات_راو_تسلسل": "apr_detector.core.sequence.validate_raw_sequence",
    "ابر_ديتيكتور_كور_ديتيكتور_بروسيس_جمّع": "apr_detector.core.detector.process_group",
    "ابر_ديتيكتور_كور_ديتيكتور_ديتيكت_ابرس": "apr_detector.core.detector.detect_aprs",
    "ابر_ديتيكتور_كور_ديتيكتور_ميرج_ابر_ريكوردس": "apr_detector.core.detector.merge_apr_records",
    "ابر_ديتيكتور_كور_سكورينج_REP": "apr_detector.core.scoring.REP",
    "ابر_ديتيكتور_كور_سكورينج_TA_ريستارت_تراكت": "apr_detector.core.scoring.TARestartTract",
    "ابر_ديتيكتور_كور_سكورينج_TA_ريستارت_ديتيكتور": "apr_detector.core.scoring.TARestartDetector",
    "ابر_ديتيكتور_كور_سكورينج_TA_ريستارت_ديتيكتور_جد_APR": "apr_detector.core.scoring.TARestartDetector.findAPR",
    "ابر_ديتيكتور_كور_سكورينج_TA_ريستارت_ديتيكتور_جد_ابرس": "apr_detector.core.scoring.TARestartDetector.find_aprs",
    "ابر_ديتيكتور_كور_سكورينج_TA_ريستارت_ديتيكتور_جلب_اتراكتس": "apr_detector.core.scoring.TARestartDetector.getAtracts",
    "ابر_ديتيكتور_كور_سكورينج_TA_ريستارت_ديتيكتور_جلب_عند_تراكتس": "apr_detector.core.scoring.TARestartDetector.get_at_tracts",
    "ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد": "apr_detector.core.scoring.ScoringConfig",
    "ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_فاليدات": "apr_detector.core.scoring.ScoringConfig.validate",
    "ابر_ديتيكتور_كور_سكورينج_صفّي_تبا_ين_سباسيرس": "apr_detector.core.scoring.filter_tpa_in_spacers",
    "ابر_ديتيكتور_كور_سكورينج_هل_سيميتريكال_تراكت": "apr_detector.core.scoring.is_symmetrical_tract",
    "ابر_ديتيكتور_كور_كومبليمينت_اعكس_كومبليمينت": "apr_detector.core.complement.reverse_complement",
    "ابر_ديتيكتور_كور_يكسيبتيونس_تسلسل_اناليسيس_خطأ": "apr_detector.core.exceptions.SequenceAnalysisError",
}

APR_DETECTOR_CONSTS = {
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_MAX_TRACT_طول": "apr_detector.config.config.APRConfig.MAX_TRACT_LENGTH",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_MERGE_APRS": "apr_detector.config.config.APRConfig.MERGE_APRS",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_MIN_NT_IN_TRACT": "apr_detector.config.config.APRConfig.MIN_NT_IN_TRACT",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_MIN_NUM_تراكتس": "apr_detector.config.config.APRConfig.MIN_NUM_TRACTS",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_MODEL_NAME": "apr_detector.config.config.APRConfig.MODEL_NAME",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_PITCH": "apr_detector.config.config.APRConfig.PITCH",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_WRITE_BED": "apr_detector.config.config.APRConfig.WRITE_BED",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_WRITE_CSV": "apr_detector.config.config.APRConfig.WRITE_CSV",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_WRITE_GFF": "apr_detector.config.config.APRConfig.WRITE_GFF",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_WRITE_تراكتس_CSV": "apr_detector.config.config.APRConfig.WRITE_TRACTS_CSV",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_WRITE_تراكتس_TSV": "apr_detector.config.config.APRConfig.WRITE_TRACTS_TSV",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_WRITE_سوماري": "apr_detector.config.config.APRConfig.WRITE_SUMMARY",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_ديتيكتيون_MODE": "apr_detector.config.config.APRConfig.DETECTION_MODE",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_سباسينج_نافذة": "apr_detector.config.config.APRConfig.SPACING_WINDOW",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_ستراند_سيليكتيون": "apr_detector.config.config.APRConfig.STRAND_SELECTION",
    "ابر_ديتيكتور_إعداد_إعداد_APR_إعداد_هاندل_امبيجواوس": "apr_detector.config.config.APRConfig.HANDLE_AMBIGUOUS",
    "ابر_ديتيكتور_كلي_اوثور_كونتاكتس": "apr_detector.cli.AUTHOR_CONTACTS",
    "ابر_ديتيكتور_كلي_اوثورس": "apr_detector.cli.AUTHORS",
    "ابر_ديتيكتور_كور_تسلسل_MIN_سيكوينسيس_FOR_باراليل": "apr_detector.core.sequence.MIN_SEQUENCES_FOR_PARALLEL",
    "ابر_ديتيكتور_كور_ديتيكتور_MIN_تراكتس_FOR_باراليل": "apr_detector.core.detector.MIN_TRACTS_FOR_PARALLEL",
    "ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_ALLOW_TA_IN_تراكتس": "apr_detector.core.scoring.ScoringConfig.ALLOW_TA_IN_TRACTS",
    "ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_MAX_TPA_PER_سباسير": "apr_detector.core.scoring.ScoringConfig.MAX_TPA_PER_SPACER",
    "ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_MIN_A_MINUS_T": "apr_detector.core.scoring.ScoringConfig.MIN_A_MINUS_T",
    "ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_PHASE_EPS": "apr_detector.core.scoring.ScoringConfig.PHASE_EPS",
    "ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_TA_ريستارت_MODE": "apr_detector.core.scoring.ScoringConfig.TA_RESTART_MODE",
    "ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_استثناء_TPA_IN_سباسيرس": "apr_detector.core.scoring.ScoringConfig.EXCLUDE_TPA_IN_SPACERS",
    "ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_استثناء_هوموبوليمير_IN_هيتيرو": "apr_detector.core.scoring.ScoringConfig.EXCLUDE_HOMOPOLYMER_IN_HETERO",
    "ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_سيميتري_MODE": "apr_detector.core.scoring.ScoringConfig.SYMMETRY_MODE",
    "ابر_ديتيكتور_كور_سكورينج_سكورينج_إعداد_ينابل_TA_ريستارت": "apr_detector.core.scoring.ScoringConfig.ENABLE_TA_RESTART",
}

IMPORT_MODULES = ['apr_detector', 'apr_detector.cli', 'apr_detector.config.config', 'apr_detector.core.complement', 'apr_detector.core.detector', 'apr_detector.core.exceptions', 'apr_detector.core.scoring', 'apr_detector.core.sequence', 'apr_detector.core.tract']
IMPORT_CHECK = r"(?<![\w.])(?:apr_detector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APR_DETECTOR_HELP = [
    "# apr_detector - مكتبة apr_detector للغة APL",
]

_APR_DETECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apr_detector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APR_DETECTOR_CONSTS:
        return APR_DETECTOR_CONSTS[word]
    if word in APR_DETECTOR_FUNCS:
        return APR_DETECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APR_DETECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APR_DETECTOR_TOKEN.sub(_apr_detector_replace, text)
