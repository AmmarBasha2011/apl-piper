"""مولّد تلقائياً — مكتبة piper لـ APL.

مكتبة piper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pypiper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIPER_FUNCS = {
    "بيبيبير_بيبيلين_بيبيلين": "pypiper.pipeline.Pipeline",
    "بيبيبير_بيبيلين_بيبيلين_تشيكبوينت": "pypiper.pipeline.Pipeline.checkpoint",
    "بيبيبير_بيبيلين_بيبيلين_ستاجيس": "pypiper.pipeline.Pipeline.stages",
    "بيبيبير_بيبيلين_بيبيلين_شغّل": "pypiper.pipeline.Pipeline.run",
    "بيبيبير_بيبيلين_بيبيلين_قائمة_أعلام": "pypiper.pipeline.Pipeline.list_flags",
    "بيبيبير_بيبيلين_بيبيلين_كومبليتيد_ستاج": "pypiper.pipeline.Pipeline.completed_stage",
    "بيبيبير_بيبيلين_بيبيلين_هالت": "pypiper.pipeline.Pipeline.halt",
    "بيبيبير_بيبيلين_بيبيلين_ورابوب": "pypiper.pipeline.Pipeline.wrapup",
    "بيبيبير_ستاج_ستاج": "pypiper.stage.Stage",
    "بيبيبير_ستاج_ستاج_شغّل": "pypiper.stage.Stage.run",
    "بيبيبير_فولدير_كونتيكست_فولدير_كونتيكست": "pypiper.folder_context.FolderContext",
    "بيبيبير_ماناجير_بيبيلين_ماناجير": "pypiper.manager.PipelineManager",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_إيقاف_بيبيلين": "pypiper.manager.PipelineManager.stop_pipeline",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_احذف_كونتينير": "pypiper.manager.PipelineManager.remove_container",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_بدء_بيبيلين": "pypiper.manager.PipelineManager.start_pipeline",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_بروسيس_كاونتير": "pypiper.manager.PipelineManager.process_counter",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_تشيكبرينت": "pypiper.manager.PipelineManager.checkprint",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_تيميستامب": "pypiper.manager.PipelineManager.timestamp",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_جلب_حالة": "pypiper.manager.PipelineManager.get_stat",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_جلب_كونتينير": "pypiper.manager.PipelineManager.get_container",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_جلب_منقضي_وقت": "pypiper.manager.PipelineManager.get_elapsed_time",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_خطأ": "pypiper.manager.PipelineManager.error",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_ديبوج": "pypiper.manager.PipelineManager.debug",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_ريبورت_نتيجة": "pypiper.manager.PipelineManager.report_result",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_ريبورت_وبجيكت": "pypiper.manager.PipelineManager.report_object",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_شغّل": "pypiper.manager.PipelineManager.run",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_فاتال": "pypiper.manager.PipelineManager.fatal",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_فيل_بيبيلين": "pypiper.manager.PipelineManager.fail_pipeline",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_كالبرينت": "pypiper.manager.PipelineManager.callprint",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_كريتيكال": "pypiper.manager.PipelineManager.critical",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_كلين_أضف": "pypiper.manager.PipelineManager.clean_add",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_كومبليت": "pypiper.manager.PipelineManager.complete",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_ماك_سور_مسار_يكسيستس": "pypiper.manager.PipelineManager.make_sure_path_exists",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_معلومات": "pypiper.manager.PipelineManager.info",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_هالت": "pypiper.manager.PipelineManager.halt",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_وارنينج": "pypiper.manager.PipelineManager.warning",
    "بيبيبير_ماناجير_بيبيلين_ماناجير_وقت_منقضي": "pypiper.manager.PipelineManager.time_elapsed",
    "بيبيبير_نجستك_NGS_تك": "pypiper.ngstk.NGSTk",
    "بيبيبير_نجستك_NGS_تك_أضف_تراك_إلى_هوب": "pypiper.ngstk.NGSTk.add_track_to_hub",
    "بيبيبير_نجستك_NGS_تك_احذف_ملف": "pypiper.ngstk.NGSTk.remove_file",
    "بيبيبير_نجستك_NGS_تك_بارس_بوتي_إحصاءات": "pypiper.ngstk.NGSTk.parse_bowtie_stats",
    "بيبيبير_نجستك_NGS_تك_بارس_دوبليكات_إحصاءات": "pypiper.ngstk.NGSTk.parse_duplicate_stats",
    "بيبيبير_نجستك_NGS_تك_بارس_قك": "pypiper.ngstk.NGSTk.parse_qc",
    "بيبيبير_نجستك_NGS_تك_بام_2_فاستق": "pypiper.ngstk.NGSTk.bam2fastq",
    "بيبيبير_نجستك_NGS_تك_بام_إلى_بيجويج": "pypiper.ngstk.NGSTk.bam_to_bigwig",
    "بيبيبير_نجستك_NGS_تك_بام_إلى_بيد": "pypiper.ngstk.NGSTk.bam_to_bed",
    "بيبيبير_نجستك_NGS_تك_بام_إلى_فاستق": "pypiper.ngstk.NGSTk.bam_to_fastq",
    "بيبيبير_نجستك_NGS_تك_بام_إلى_فاستق_اوك": "pypiper.ngstk.NGSTk.bam_to_fastq_awk",
    "بيبيبير_نجستك_NGS_تك_بام_إلى_فاستق_بيدتولس": "pypiper.ngstk.NGSTk.bam_to_fastq_bedtools",
    "بيبيبير_نجستك_NGS_تك_بام_كونفيرسيونس": "pypiper.ngstk.NGSTk.bam_conversions",
    "بيبيبير_نجستك_NGS_تك_بريسيق_كورف": "pypiper.ngstk.NGSTk.preseq_curve",
    "بيبيبير_نجستك_NGS_تك_بريسيق_كوفيراج": "pypiper.ngstk.NGSTk.preseq_coverage",
    "بيبيبير_نجستك_NGS_تك_بريسيق_يكسترابولات": "pypiper.ngstk.NGSTk.preseq_extrapolate",
    "بيبيبير_نجستك_NGS_تك_بلوت_اتاكسيق_أدرج_سيزيس": "pypiper.ngstk.NGSTk.plot_atacseq_insert_sizes",
    "بيبيبير_نجستك_NGS_تك_بوتي_2_طبّق": "pypiper.ngstk.NGSTk.bowtie2_map",
    "بيبيبير_نجستك_NGS_تك_بيكارد_مارك_دوبليكاتيس": "pypiper.ngstk.NGSTk.picard_mark_duplicates",
    "بيبيبير_نجستك_NGS_تك_تريموماتيك": "pypiper.ngstk.NGSTk.trimmomatic",
    "بيبيبير_نجستك_NGS_تك_تشيك_تريم": "pypiper.ngstk.NGSTk.check_trim",
    "بيبيبير_نجستك_NGS_تك_تشيك_فاستق": "pypiper.ngstk.NGSTk.check_fastq",
    "بيبيبير_نجستك_NGS_تك_تشيك_كوماند": "pypiper.ngstk.NGSTk.check_command",
    "بيبيبير_نجستك_NGS_تك_توب_هات_طبّق": "pypiper.ngstk.NGSTk.topHat_map",
    "بيبيبير_نجستك_NGS_تك_جلب_اقرأ_نوع": "pypiper.ngstk.NGSTk.get_read_type",
    "بيبيبير_نجستك_NGS_تك_جلب_بيك_رقم": "pypiper.ngstk.NGSTk.get_peak_number",
    "بيبيبير_نجستك_NGS_تك_جلب_تشرس_فروم_بام": "pypiper.ngstk.NGSTk.get_chrs_from_bam",
    "بيبيبير_نجستك_NGS_تك_جلب_فراجمينت_سيزيس": "pypiper.ngstk.NGSTk.get_fragment_sizes",
    "بيبيبير_نجستك_NGS_تك_جلب_فريب": "pypiper.ngstk.NGSTk.get_frip",
    "بيبيبير_نجستك_NGS_تك_جلب_ملف_حجم": "pypiper.ngstk.NGSTk.get_file_size",
    "بيبيبير_نجستك_NGS_تك_جلب_ميتوتشوندريال_ريدس": "pypiper.ngstk.NGSTk.get_mitochondrial_reads",
    "بيبيبير_نجستك_NGS_تك_جلب_ينبوت_يكست": "pypiper.ngstk.NGSTk.get_input_ext",
    "بيبيبير_نجستك_NGS_تك_جينوم_ويد_كوفيراج": "pypiper.ngstk.NGSTk.genome_wide_coverage",
    "بيبيبير_نجستك_NGS_تك_رتّب_فهرس_بام": "pypiper.ngstk.NGSTk.sort_index_bam",
    "بيبيبير_نجستك_NGS_تك_زينبا_استدعاء_بيكس": "pypiper.ngstk.NGSTk.zinba_call_peaks",
    "بيبيبير_نجستك_NGS_تك_سام_كونفيرسيونس": "pypiper.ngstk.NGSTk.sam_conversions",
    "بيبيبير_نجستك_NGS_تك_سامبامبا_احذف_دوبليكاتيس": "pypiper.ngstk.NGSTk.sambamba_remove_duplicates",
    "بيبيبير_نجستك_NGS_تك_سامتولس_عرض": "pypiper.ngstk.NGSTk.samtools_view",
    "بيبيبير_نجستك_NGS_تك_سامتولس_فهرس": "pypiper.ngstk.NGSTk.samtools_index",
    "بيبيبير_نجستك_NGS_تك_سب_استدعاء_بيكس": "pypiper.ngstk.NGSTk.spp_call_peaks",
    "بيبيبير_نجستك_NGS_تك_سكيوير": "pypiper.ngstk.NGSTk.skewer",
    "بيبيبير_نجستك_NGS_تك_سلورم_سوبميت_جوب": "pypiper.ngstk.NGSTk.slurm_submit_job",
    "بيبيبير_نجستك_NGS_تك_سلورم_فوتير": "pypiper.ngstk.NGSTk.slurm_footer",
    "بيبيبير_نجستك_NGS_تك_سلورم_هيدير": "pypiper.ngstk.NGSTk.slurm_header",
    "بيبيبير_نجستك_NGS_تك_سيمبل_فريب": "pypiper.ngstk.NGSTk.simple_frip",
    "بيبيبير_نجستك_NGS_تك_سينتير_بيكس_عند_موتيفس": "pypiper.ngstk.NGSTk.center_peaks_on_motifs",
    "بيبيبير_نجستك_NGS_تك_شغّل_سب": "pypiper.ngstk.NGSTk.run_spp",
    "بيبيبير_نجستك_NGS_تك_شيفت_ريدس": "pypiper.ngstk.NGSTk.shift_reads",
    "بيبيبير_نجستك_NGS_تك_صفّي_بيكس_مابابيليتي": "pypiper.ngstk.NGSTk.filter_peaks_mappability",
    "بيبيبير_نجستك_NGS_تك_صفّي_ريدس": "pypiper.ngstk.NGSTk.filter_reads",
    "بيبيبير_نجستك_NGS_تك_عدد_أسطر": "pypiper.ngstk.NGSTk.count_lines",
    "بيبيبير_نجستك_NGS_تك_عدد_أسطر_اضمم": "pypiper.ngstk.NGSTk.count_lines_zip",
    "بيبيبير_نجستك_NGS_تك_عدد_ريدس": "pypiper.ngstk.NGSTk.count_reads",
    "بيبيبير_نجستك_NGS_تك_عدد_علم_ريدس": "pypiper.ngstk.NGSTk.count_flag_reads",
    "بيبيبير_نجستك_NGS_تك_عدد_فريد_ريدس": "pypiper.ngstk.NGSTk.count_unique_reads",
    "بيبيبير_نجستك_NGS_تك_عدد_فريد_مابيد_ريدس": "pypiper.ngstk.NGSTk.count_unique_mapped_reads",
    "بيبيبير_نجستك_NGS_تك_عدد_فيل_ريدس": "pypiper.ngstk.NGSTk.count_fail_reads",
    "بيبيبير_نجستك_NGS_تك_عدد_كونكوردانت": "pypiper.ngstk.NGSTk.count_concordant",
    "بيبيبير_نجستك_NGS_تك_عدد_مابيد_ريدس": "pypiper.ngstk.NGSTk.count_mapped_reads",
    "بيبيبير_نجستك_NGS_تك_عدد_مولتيمابينج_ريدس": "pypiper.ngstk.NGSTk.count_multimapping_reads",
    "بيبيبير_نجستك_NGS_تك_عدد_ونيكويليمابينج_ريدس": "pypiper.ngstk.NGSTk.count_uniquelymapping_reads",
    "بيبيبير_نجستك_NGS_تك_فاستقك": "pypiper.ngstk.NGSTk.fastqc",
    "بيبيبير_نجستك_NGS_تك_فاستقك_رينام": "pypiper.ngstk.NGSTk.fastqc_rename",
    "بيبيبير_نجستك_NGS_تك_فاليدات_بام": "pypiper.ngstk.NGSTk.validate_bam",
    "بيبيبير_نجستك_NGS_تك_فهرس_بام": "pypiper.ngstk.NGSTk.index_bam",
    "بيبيبير_نجستك_NGS_تك_كالك_فريب": "pypiper.ngstk.NGSTk.calc_frip",
    "بيبيبير_نجستك_NGS_تك_كالكولات_فريب": "pypiper.ngstk.NGSTk.calculate_frip",
    "بيبيبير_نجستك_NGS_تك_كاليستو": "pypiper.ngstk.NGSTk.kallisto",
    "بيبيبير_نجستك_NGS_تك_لينك_إلى_تراك_هوب": "pypiper.ngstk.NGSTk.link_to_track_hub",
    "بيبيبير_نجستك_NGS_تك_مارك_دوبليكاتيس": "pypiper.ngstk.NGSTk.mark_duplicates",
    "بيبيبير_نجستك_NGS_تك_ماك_دير": "pypiper.ngstk.NGSTk.make_dir",
    "بيبيبير_نجستك_NGS_تك_ماك_سور_مسار_يكسيستس": "pypiper.ngstk.NGSTk.make_sure_path_exists",
    "بيبيبير_نجستك_NGS_تك_ماكس_2_استدعاء_بيكس": "pypiper.ngstk.NGSTk.macs2_call_peaks",
    "بيبيبير_نجستك_NGS_تك_ماكس_2_استدعاء_بيكس_اتاكسيق": "pypiper.ngstk.NGSTk.macs2_call_peaks_atacseq",
    "بيبيبير_نجستك_NGS_تك_ماكس_2_بلوت_موديل": "pypiper.ngstk.NGSTk.macs2_plot_model",
    "بيبيبير_نجستك_NGS_تك_موف_ملف": "pypiper.ngstk.NGSTk.move_file",
    "بيبيبير_نجستك_NGS_تك_ميرج_بامس": "pypiper.ngstk.NGSTk.merge_bams",
    "بيبيبير_نجستك_NGS_تك_ميرج_بامس_سامتولس": "pypiper.ngstk.NGSTk.merge_bams_samtools",
    "بيبيبير_نجستك_NGS_تك_ميرج_فاستق": "pypiper.ngstk.NGSTk.merge_fastq",
    "بيبيبير_نجستك_NGS_تك_ميرج_ور_لينك": "pypiper.ngstk.NGSTk.merge_or_link",
    "بيبيبير_نجستك_NGS_تك_هتسيق_عدد": "pypiper.ngstk.NGSTk.htseq_count",
    "بيبيبير_نجستك_NGS_تك_هومير_انوتات_ب_بيكس": "pypiper.ngstk.NGSTk.homer_annotate_pPeaks",
    "بيبيبير_نجستك_NGS_تك_هومير_جد_موتيفس": "pypiper.ngstk.NGSTk.homer_find_motifs",
    "بيبيبير_نجستك_NGS_تك_ينبوت_إلى_فاستق": "pypiper.ngstk.NGSTk.input_to_fastq",
    "بيبيبير_نجستك_NGS_تولس": "pypiper.ngstk.NGSTools",
    "بيبيبير_وتيلس_أضف_بيبيبير_ارجس": "pypiper.utils.add_pypiper_args",
    "بيبيبير_وتيلس_بويلد_عينة_باثس": "pypiper.utils.build_sample_paths",
    "بيبيبير_وتيلس_بويلد_كوماند": "pypiper.utils.build_command",
    "بيبيبير_وتيلس_تشيك_كل_كوماندس": "pypiper.utils.check_all_commands",
    "بيبيبير_وتيلس_جلب_أول_قيمة": "pypiper.utils.get_first_value",
    "بيبيبير_وتيلس_ديتيرمين_ونكالابل": "pypiper.utils.determine_uncallable",
    "بيبيبير_وتيلس_رأس": "pypiper.utils.head",
    "بيبيبير_وتيلس_لوجير_فيا_كلي": "pypiper.utils.logger_via_cli",
    "بيبيبير_وتيلس_نتيجة_فورماتير_ماركدون": "pypiper.utils.result_formatter_markdown",
    "بيبيبير_وتيلس_هل_جزيبيد_فاستق": "pypiper.utils.is_gzipped_fastq",
    "بيبيبير_وتيلس_هل_سام_ور_بام": "pypiper.utils.is_sam_or_bam",
    "بيبيبير_وتيلس_هل_فاستق": "pypiper.utils.is_fastq",
    "بيبيبير_وتيلس_هل_ونزيبيد_فاستق": "pypiper.utils.is_unzipped_fastq",
    "بيبيبير_يتشو_قاموس_يتشو_قاموس": "pypiper.echo_dict.EchoDict",
    "بيبيبير_يكسيبتيونس_بيبيلين_خطأ": "pypiper.exceptions.PipelineError",
    "بيبيبير_يكسيبتيونس_بيبيلين_هالت": "pypiper.exceptions.PipelineHalt",
    "بيبيبير_يكسيبتيونس_سوبروسيس_خطأ": "pypiper.exceptions.SubprocessError",
    "بيبيبير_يكسيبتيونس_ميسينج_تشيكبوينت_خطأ": "pypiper.exceptions.MissingCheckpointError",
    "بيبيبير_يكسيبتيونس_ونسوبورتيد_فيليتيب_استثناء": "pypiper.exceptions.UnsupportedFiletypeException",
    "بيبيبير_يكسيبتيونس_ونكنون_بيبيلين_ستاج_خطأ": "pypiper.exceptions.UnknownPipelineStageError",
    "بيبيبير_يكسيبتيونس_يليجال_بيبيلين_ديفينيتيون_خطأ": "pypiper.exceptions.IllegalPipelineDefinitionError",
    "بيبيبير_يكسيبتيونس_يليجال_بيبيلين_يكسيكوتيون_خطأ": "pypiper.exceptions.IllegalPipelineExecutionError",
}

PIPER_CONSTS = {
    "بيبيبير_FAIL_FLAG": "pypiper.FAIL_FLAG",
    "بيبيبير_PAUSE_FLAG": "pypiper.PAUSE_FLAG",
    "بيبيبير_RUN_FLAG": "pypiper.RUN_FLAG",
    "بيبيبير_WAIT_FLAG": "pypiper.WAIT_FLAG",
    "بيبيبير_أعلام_FAIL_FLAG": "pypiper.flags.FAIL_FLAG",
    "بيبيبير_أعلام_PAUSE_FLAG": "pypiper.flags.PAUSE_FLAG",
    "بيبيبير_أعلام_RUN_FLAG": "pypiper.flags.RUN_FLAG",
    "بيبيبير_أعلام_WAIT_FLAG": "pypiper.flags.WAIT_FLAG",
    "بيبيبير_أعلام_كومبليت_FLAG": "pypiper.flags.COMPLETE_FLAG",
    "بيبيبير_كومبليت_FLAG": "pypiper.COMPLETE_FLAG",
    "بيبيبير_كونست_STAGE_NAME_SPACE_ريبلاسيمينت": "pypiper.const.STAGE_NAME_SPACE_REPLACEMENT",
    "بيبيبير_كونست_افتراضي_عينة_NAME": "pypiper.const.DEFAULT_SAMPLE_NAME",
    "بيبيبير_كونست_بيبيلين_تشيكبوينت_ديليميتير": "pypiper.const.PIPELINE_CHECKPOINT_DELIMITER",
    "بيبيبير_كونست_تشيكبوينت_يكستينسيون": "pypiper.const.CHECKPOINT_EXTENSION",
    "بيبيبير_ماناجير_FAIL_FLAG": "pypiper.manager.FAIL_FLAG",
    "بيبيبير_ماناجير_LOCK_بريفيكس": "pypiper.manager.LOCK_PREFIX",
    "بيبيبير_ماناجير_PAUSE_FLAG": "pypiper.manager.PAUSE_FLAG",
    "بيبيبير_ماناجير_RUN_FLAG": "pypiper.manager.RUN_FLAG",
    "بيبيبير_ماناجير_WAIT_FLAG": "pypiper.manager.WAIT_FLAG",
    "بيبيبير_ماناجير_افتراضي_عينة_NAME": "pypiper.manager.DEFAULT_SAMPLE_NAME",
    "بيبيبير_ماناجير_كومبليت_FLAG": "pypiper.manager.COMPLETE_FLAG",
    "بيبيبير_ماناجير_لوجفيل_سوفيكس": "pypiper.manager.LOGFILE_SUFFIX",
    "بيبيبير_وتيلس_PIPE": "pypiper.utils.PIPE",
    "بيبيبير_وتيلس_STAGE_NAME_SPACE_ريبلاسيمينت": "pypiper.utils.STAGE_NAME_SPACE_REPLACEMENT",
    "بيبيبير_وتيلس_بيبيلين_تشيكبوينت_ديليميتير": "pypiper.utils.PIPELINE_CHECKPOINT_DELIMITER",
    "بيبيبير_وتيلس_تشيكبوينت_يكستينسيون": "pypiper.utils.CHECKPOINT_EXTENSION",
}

IMPORT_MODULES = ['pypiper', 'pypiper.const', 'pypiper.echo_dict', 'pypiper.exceptions', 'pypiper.flags', 'pypiper.folder_context', 'pypiper.manager', 'pypiper.ngstk', 'pypiper.pipeline', 'pypiper.stage', 'pypiper.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pypiper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIPER_HELP = [
    "# piper - مكتبة piper للغة APL",
]

_PIPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _piper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIPER_CONSTS:
        return PIPER_CONSTS[word]
    if word in PIPER_FUNCS:
        return PIPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIPER_TOKEN.sub(_piper_replace, text)
