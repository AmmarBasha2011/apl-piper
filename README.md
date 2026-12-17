# مكتبة pypiper للغة APL

مكتبة pypiper للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pypiper`.

## التثبيت

```
عمار مكتبة تحميل pypiper
```

أو من داخل مشروعك:

```apl
استورد pypiper
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pypiper`، فلازم تكون متسطبة:

```
pip install piper
```

## الكلمات اللي بتضيفها

**170 عنصراً عربياً** (الدوال: 144، الثوابت: 26).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيبيبير_بيبيلين_بيبيلين` | `pypiper.pipeline.Pipeline` | دالة |
| `بيبيبير_بيبيلين_بيبيلين_تشيكبوينت` | `pypiper.pipeline.Pipeline.checkpoint` | دالة |
| `بيبيبير_بيبيلين_بيبيلين_ستاجيس` | `pypiper.pipeline.Pipeline.stages` | دالة |
| `بيبيبير_بيبيلين_بيبيلين_شغّل` | `pypiper.pipeline.Pipeline.run` | دالة |
| `بيبيبير_بيبيلين_بيبيلين_قائمة_أعلام` | `pypiper.pipeline.Pipeline.list_flags` | دالة |
| `بيبيبير_بيبيلين_بيبيلين_كومبليتيد_ستاج` | `pypiper.pipeline.Pipeline.completed_stage` | دالة |
| `بيبيبير_بيبيلين_بيبيلين_هالت` | `pypiper.pipeline.Pipeline.halt` | دالة |
| `بيبيبير_بيبيلين_بيبيلين_ورابوب` | `pypiper.pipeline.Pipeline.wrapup` | دالة |
| `بيبيبير_ستاج_ستاج` | `pypiper.stage.Stage` | دالة |
| `بيبيبير_ستاج_ستاج_شغّل` | `pypiper.stage.Stage.run` | دالة |
| `بيبيبير_فولدير_كونتيكست_فولدير_كونتيكست` | `pypiper.folder_context.FolderContext` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير` | `pypiper.manager.PipelineManager` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_إيقاف_بيبيلين` | `pypiper.manager.PipelineManager.stop_pipeline` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_احذف_كونتينير` | `pypiper.manager.PipelineManager.remove_container` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_بدء_بيبيلين` | `pypiper.manager.PipelineManager.start_pipeline` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_بروسيس_كاونتير` | `pypiper.manager.PipelineManager.process_counter` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_تشيكبرينت` | `pypiper.manager.PipelineManager.checkprint` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_تيميستامب` | `pypiper.manager.PipelineManager.timestamp` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_جلب_حالة` | `pypiper.manager.PipelineManager.get_stat` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_جلب_كونتينير` | `pypiper.manager.PipelineManager.get_container` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_جلب_منقضي_وقت` | `pypiper.manager.PipelineManager.get_elapsed_time` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_خطأ` | `pypiper.manager.PipelineManager.error` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_ديبوج` | `pypiper.manager.PipelineManager.debug` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_ريبورت_نتيجة` | `pypiper.manager.PipelineManager.report_result` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_ريبورت_وبجيكت` | `pypiper.manager.PipelineManager.report_object` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_شغّل` | `pypiper.manager.PipelineManager.run` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_فاتال` | `pypiper.manager.PipelineManager.fatal` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_فيل_بيبيلين` | `pypiper.manager.PipelineManager.fail_pipeline` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_كالبرينت` | `pypiper.manager.PipelineManager.callprint` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_كريتيكال` | `pypiper.manager.PipelineManager.critical` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_كلين_أضف` | `pypiper.manager.PipelineManager.clean_add` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_كومبليت` | `pypiper.manager.PipelineManager.complete` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_ماك_سور_مسار_يكسيستس` | `pypiper.manager.PipelineManager.make_sure_path_exists` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_معلومات` | `pypiper.manager.PipelineManager.info` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_هالت` | `pypiper.manager.PipelineManager.halt` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_وارنينج` | `pypiper.manager.PipelineManager.warning` | دالة |
| `بيبيبير_ماناجير_بيبيلين_ماناجير_وقت_منقضي` | `pypiper.manager.PipelineManager.time_elapsed` | دالة |
| `بيبيبير_نجستك_NGS_تك` | `pypiper.ngstk.NGSTk` | دالة |
| `بيبيبير_نجستك_NGS_تك_أضف_تراك_إلى_هوب` | `pypiper.ngstk.NGSTk.add_track_to_hub` | دالة |
| `بيبيبير_نجستك_NGS_تك_احذف_ملف` | `pypiper.ngstk.NGSTk.remove_file` | دالة |
| `بيبيبير_نجستك_NGS_تك_بارس_بوتي_إحصاءات` | `pypiper.ngstk.NGSTk.parse_bowtie_stats` | دالة |
| `بيبيبير_نجستك_NGS_تك_بارس_دوبليكات_إحصاءات` | `pypiper.ngstk.NGSTk.parse_duplicate_stats` | دالة |
| `بيبيبير_نجستك_NGS_تك_بارس_قك` | `pypiper.ngstk.NGSTk.parse_qc` | دالة |
| `بيبيبير_نجستك_NGS_تك_بام_2_فاستق` | `pypiper.ngstk.NGSTk.bam2fastq` | دالة |
| `بيبيبير_نجستك_NGS_تك_بام_إلى_بيجويج` | `pypiper.ngstk.NGSTk.bam_to_bigwig` | دالة |
| `بيبيبير_نجستك_NGS_تك_بام_إلى_بيد` | `pypiper.ngstk.NGSTk.bam_to_bed` | دالة |
| `بيبيبير_نجستك_NGS_تك_بام_إلى_فاستق` | `pypiper.ngstk.NGSTk.bam_to_fastq` | دالة |
| `بيبيبير_نجستك_NGS_تك_بام_إلى_فاستق_اوك` | `pypiper.ngstk.NGSTk.bam_to_fastq_awk` | دالة |
| `بيبيبير_نجستك_NGS_تك_بام_إلى_فاستق_بيدتولس` | `pypiper.ngstk.NGSTk.bam_to_fastq_bedtools` | دالة |
| `بيبيبير_نجستك_NGS_تك_بام_كونفيرسيونس` | `pypiper.ngstk.NGSTk.bam_conversions` | دالة |
| `بيبيبير_نجستك_NGS_تك_بريسيق_كورف` | `pypiper.ngstk.NGSTk.preseq_curve` | دالة |
| `بيبيبير_نجستك_NGS_تك_بريسيق_كوفيراج` | `pypiper.ngstk.NGSTk.preseq_coverage` | دالة |
| `بيبيبير_نجستك_NGS_تك_بريسيق_يكسترابولات` | `pypiper.ngstk.NGSTk.preseq_extrapolate` | دالة |
| `بيبيبير_نجستك_NGS_تك_بلوت_اتاكسيق_أدرج_سيزيس` | `pypiper.ngstk.NGSTk.plot_atacseq_insert_sizes` | دالة |
| `بيبيبير_نجستك_NGS_تك_بوتي_2_طبّق` | `pypiper.ngstk.NGSTk.bowtie2_map` | دالة |
| `بيبيبير_نجستك_NGS_تك_بيكارد_مارك_دوبليكاتيس` | `pypiper.ngstk.NGSTk.picard_mark_duplicates` | دالة |
| `بيبيبير_نجستك_NGS_تك_تريموماتيك` | `pypiper.ngstk.NGSTk.trimmomatic` | دالة |
| `بيبيبير_نجستك_NGS_تك_تشيك_تريم` | `pypiper.ngstk.NGSTk.check_trim` | دالة |
| `بيبيبير_نجستك_NGS_تك_تشيك_فاستق` | `pypiper.ngstk.NGSTk.check_fastq` | دالة |
| `بيبيبير_نجستك_NGS_تك_تشيك_كوماند` | `pypiper.ngstk.NGSTk.check_command` | دالة |
| `بيبيبير_نجستك_NGS_تك_توب_هات_طبّق` | `pypiper.ngstk.NGSTk.topHat_map` | دالة |
| `بيبيبير_نجستك_NGS_تك_جلب_اقرأ_نوع` | `pypiper.ngstk.NGSTk.get_read_type` | دالة |
| `بيبيبير_نجستك_NGS_تك_جلب_بيك_رقم` | `pypiper.ngstk.NGSTk.get_peak_number` | دالة |
| `بيبيبير_نجستك_NGS_تك_جلب_تشرس_فروم_بام` | `pypiper.ngstk.NGSTk.get_chrs_from_bam` | دالة |
| `بيبيبير_نجستك_NGS_تك_جلب_فراجمينت_سيزيس` | `pypiper.ngstk.NGSTk.get_fragment_sizes` | دالة |
| `بيبيبير_نجستك_NGS_تك_جلب_فريب` | `pypiper.ngstk.NGSTk.get_frip` | دالة |
| `بيبيبير_نجستك_NGS_تك_جلب_ملف_حجم` | `pypiper.ngstk.NGSTk.get_file_size` | دالة |
| `بيبيبير_نجستك_NGS_تك_جلب_ميتوتشوندريال_ريدس` | `pypiper.ngstk.NGSTk.get_mitochondrial_reads` | دالة |
| `بيبيبير_نجستك_NGS_تك_جلب_ينبوت_يكست` | `pypiper.ngstk.NGSTk.get_input_ext` | دالة |
| `بيبيبير_نجستك_NGS_تك_جينوم_ويد_كوفيراج` | `pypiper.ngstk.NGSTk.genome_wide_coverage` | دالة |
| `بيبيبير_نجستك_NGS_تك_رتّب_فهرس_بام` | `pypiper.ngstk.NGSTk.sort_index_bam` | دالة |
| `بيبيبير_نجستك_NGS_تك_زينبا_استدعاء_بيكس` | `pypiper.ngstk.NGSTk.zinba_call_peaks` | دالة |
| `بيبيبير_نجستك_NGS_تك_سام_كونفيرسيونس` | `pypiper.ngstk.NGSTk.sam_conversions` | دالة |
| `بيبيبير_نجستك_NGS_تك_سامبامبا_احذف_دوبليكاتيس` | `pypiper.ngstk.NGSTk.sambamba_remove_duplicates` | دالة |
| `بيبيبير_نجستك_NGS_تك_سامتولس_عرض` | `pypiper.ngstk.NGSTk.samtools_view` | دالة |
| `بيبيبير_نجستك_NGS_تك_سامتولس_فهرس` | `pypiper.ngstk.NGSTk.samtools_index` | دالة |
| `بيبيبير_نجستك_NGS_تك_سب_استدعاء_بيكس` | `pypiper.ngstk.NGSTk.spp_call_peaks` | دالة |
| `بيبيبير_نجستك_NGS_تك_سكيوير` | `pypiper.ngstk.NGSTk.skewer` | دالة |
| `بيبيبير_نجستك_NGS_تك_سلورم_سوبميت_جوب` | `pypiper.ngstk.NGSTk.slurm_submit_job` | دالة |
| `بيبيبير_نجستك_NGS_تك_سلورم_فوتير` | `pypiper.ngstk.NGSTk.slurm_footer` | دالة |
| `بيبيبير_نجستك_NGS_تك_سلورم_هيدير` | `pypiper.ngstk.NGSTk.slurm_header` | دالة |
| `بيبيبير_نجستك_NGS_تك_سيمبل_فريب` | `pypiper.ngstk.NGSTk.simple_frip` | دالة |
| `بيبيبير_نجستك_NGS_تك_سينتير_بيكس_عند_موتيفس` | `pypiper.ngstk.NGSTk.center_peaks_on_motifs` | دالة |
| `بيبيبير_نجستك_NGS_تك_شغّل_سب` | `pypiper.ngstk.NGSTk.run_spp` | دالة |
| `بيبيبير_نجستك_NGS_تك_شيفت_ريدس` | `pypiper.ngstk.NGSTk.shift_reads` | دالة |
| `بيبيبير_نجستك_NGS_تك_صفّي_بيكس_مابابيليتي` | `pypiper.ngstk.NGSTk.filter_peaks_mappability` | دالة |
| `بيبيبير_نجستك_NGS_تك_صفّي_ريدس` | `pypiper.ngstk.NGSTk.filter_reads` | دالة |
| `بيبيبير_نجستك_NGS_تك_عدد_أسطر` | `pypiper.ngstk.NGSTk.count_lines` | دالة |
| `بيبيبير_نجستك_NGS_تك_عدد_أسطر_اضمم` | `pypiper.ngstk.NGSTk.count_lines_zip` | دالة |
| `بيبيبير_نجستك_NGS_تك_عدد_ريدس` | `pypiper.ngstk.NGSTk.count_reads` | دالة |
| `بيبيبير_نجستك_NGS_تك_عدد_علم_ريدس` | `pypiper.ngstk.NGSTk.count_flag_reads` | دالة |
| `بيبيبير_نجستك_NGS_تك_عدد_فريد_ريدس` | `pypiper.ngstk.NGSTk.count_unique_reads` | دالة |
| `بيبيبير_نجستك_NGS_تك_عدد_فريد_مابيد_ريدس` | `pypiper.ngstk.NGSTk.count_unique_mapped_reads` | دالة |
| `بيبيبير_نجستك_NGS_تك_عدد_فيل_ريدس` | `pypiper.ngstk.NGSTk.count_fail_reads` | دالة |
| `بيبيبير_نجستك_NGS_تك_عدد_كونكوردانت` | `pypiper.ngstk.NGSTk.count_concordant` | دالة |
| `بيبيبير_نجستك_NGS_تك_عدد_مابيد_ريدس` | `pypiper.ngstk.NGSTk.count_mapped_reads` | دالة |
| `بيبيبير_نجستك_NGS_تك_عدد_مولتيمابينج_ريدس` | `pypiper.ngstk.NGSTk.count_multimapping_reads` | دالة |
| `بيبيبير_نجستك_NGS_تك_عدد_ونيكويليمابينج_ريدس` | `pypiper.ngstk.NGSTk.count_uniquelymapping_reads` | دالة |
| `بيبيبير_نجستك_NGS_تك_فاستقك` | `pypiper.ngstk.NGSTk.fastqc` | دالة |
| `بيبيبير_نجستك_NGS_تك_فاستقك_رينام` | `pypiper.ngstk.NGSTk.fastqc_rename` | دالة |
| `بيبيبير_نجستك_NGS_تك_فاليدات_بام` | `pypiper.ngstk.NGSTk.validate_bam` | دالة |
| `بيبيبير_نجستك_NGS_تك_فهرس_بام` | `pypiper.ngstk.NGSTk.index_bam` | دالة |
| `بيبيبير_نجستك_NGS_تك_كالك_فريب` | `pypiper.ngstk.NGSTk.calc_frip` | دالة |
| `بيبيبير_نجستك_NGS_تك_كالكولات_فريب` | `pypiper.ngstk.NGSTk.calculate_frip` | دالة |
| `بيبيبير_نجستك_NGS_تك_كاليستو` | `pypiper.ngstk.NGSTk.kallisto` | دالة |
| `بيبيبير_نجستك_NGS_تك_لينك_إلى_تراك_هوب` | `pypiper.ngstk.NGSTk.link_to_track_hub` | دالة |
| `بيبيبير_نجستك_NGS_تك_مارك_دوبليكاتيس` | `pypiper.ngstk.NGSTk.mark_duplicates` | دالة |
| `بيبيبير_نجستك_NGS_تك_ماك_دير` | `pypiper.ngstk.NGSTk.make_dir` | دالة |
| `بيبيبير_نجستك_NGS_تك_ماك_سور_مسار_يكسيستس` | `pypiper.ngstk.NGSTk.make_sure_path_exists` | دالة |
| `بيبيبير_نجستك_NGS_تك_ماكس_2_استدعاء_بيكس` | `pypiper.ngstk.NGSTk.macs2_call_peaks` | دالة |
| `بيبيبير_نجستك_NGS_تك_ماكس_2_استدعاء_بيكس_اتاكسيق` | `pypiper.ngstk.NGSTk.macs2_call_peaks_atacseq` | دالة |
| `بيبيبير_نجستك_NGS_تك_ماكس_2_بلوت_موديل` | `pypiper.ngstk.NGSTk.macs2_plot_model` | دالة |
| `بيبيبير_نجستك_NGS_تك_موف_ملف` | `pypiper.ngstk.NGSTk.move_file` | دالة |
| `بيبيبير_نجستك_NGS_تك_ميرج_بامس` | `pypiper.ngstk.NGSTk.merge_bams` | دالة |
| `بيبيبير_نجستك_NGS_تك_ميرج_بامس_سامتولس` | `pypiper.ngstk.NGSTk.merge_bams_samtools` | دالة |
| `بيبيبير_نجستك_NGS_تك_ميرج_فاستق` | `pypiper.ngstk.NGSTk.merge_fastq` | دالة |
| `بيبيبير_نجستك_NGS_تك_ميرج_ور_لينك` | `pypiper.ngstk.NGSTk.merge_or_link` | دالة |
| `بيبيبير_نجستك_NGS_تك_هتسيق_عدد` | `pypiper.ngstk.NGSTk.htseq_count` | دالة |
| `بيبيبير_نجستك_NGS_تك_هومير_انوتات_ب_بيكس` | `pypiper.ngstk.NGSTk.homer_annotate_pPeaks` | دالة |
| `بيبيبير_نجستك_NGS_تك_هومير_جد_موتيفس` | `pypiper.ngstk.NGSTk.homer_find_motifs` | دالة |
| `بيبيبير_نجستك_NGS_تك_ينبوت_إلى_فاستق` | `pypiper.ngstk.NGSTk.input_to_fastq` | دالة |
| `بيبيبير_نجستك_NGS_تولس` | `pypiper.ngstk.NGSTools` | دالة |
| `بيبيبير_وتيلس_أضف_بيبيبير_ارجس` | `pypiper.utils.add_pypiper_args` | دالة |
| `بيبيبير_وتيلس_بويلد_عينة_باثس` | `pypiper.utils.build_sample_paths` | دالة |
| `بيبيبير_وتيلس_بويلد_كوماند` | `pypiper.utils.build_command` | دالة |
| `بيبيبير_وتيلس_تشيك_كل_كوماندس` | `pypiper.utils.check_all_commands` | دالة |
| `بيبيبير_وتيلس_جلب_أول_قيمة` | `pypiper.utils.get_first_value` | دالة |
| `بيبيبير_وتيلس_ديتيرمين_ونكالابل` | `pypiper.utils.determine_uncallable` | دالة |
| `بيبيبير_وتيلس_رأس` | `pypiper.utils.head` | دالة |
| `بيبيبير_وتيلس_لوجير_فيا_كلي` | `pypiper.utils.logger_via_cli` | دالة |
| `بيبيبير_وتيلس_نتيجة_فورماتير_ماركدون` | `pypiper.utils.result_formatter_markdown` | دالة |
| `بيبيبير_وتيلس_هل_جزيبيد_فاستق` | `pypiper.utils.is_gzipped_fastq` | دالة |
| `بيبيبير_وتيلس_هل_سام_ور_بام` | `pypiper.utils.is_sam_or_bam` | دالة |
| `بيبيبير_وتيلس_هل_فاستق` | `pypiper.utils.is_fastq` | دالة |
| `بيبيبير_وتيلس_هل_ونزيبيد_فاستق` | `pypiper.utils.is_unzipped_fastq` | دالة |
| `بيبيبير_يتشو_قاموس_يتشو_قاموس` | `pypiper.echo_dict.EchoDict` | دالة |
| `بيبيبير_يكسيبتيونس_بيبيلين_خطأ` | `pypiper.exceptions.PipelineError` | دالة |
| `بيبيبير_يكسيبتيونس_بيبيلين_هالت` | `pypiper.exceptions.PipelineHalt` | دالة |
| `بيبيبير_يكسيبتيونس_سوبروسيس_خطأ` | `pypiper.exceptions.SubprocessError` | دالة |
| `بيبيبير_يكسيبتيونس_ميسينج_تشيكبوينت_خطأ` | `pypiper.exceptions.MissingCheckpointError` | دالة |
| `بيبيبير_يكسيبتيونس_ونسوبورتيد_فيليتيب_استثناء` | `pypiper.exceptions.UnsupportedFiletypeException` | دالة |
| `بيبيبير_يكسيبتيونس_ونكنون_بيبيلين_ستاج_خطأ` | `pypiper.exceptions.UnknownPipelineStageError` | دالة |
| `بيبيبير_يكسيبتيونس_يليجال_بيبيلين_ديفينيتيون_خطأ` | `pypiper.exceptions.IllegalPipelineDefinitionError` | دالة |
| `بيبيبير_يكسيبتيونس_يليجال_بيبيلين_يكسيكوتيون_خطأ` | `pypiper.exceptions.IllegalPipelineExecutionError` | دالة |
| `بيبيبير_FAIL_FLAG` | `pypiper.FAIL_FLAG` | ثابت |
| `بيبيبير_PAUSE_FLAG` | `pypiper.PAUSE_FLAG` | ثابت |
| `بيبيبير_RUN_FLAG` | `pypiper.RUN_FLAG` | ثابت |
| `بيبيبير_WAIT_FLAG` | `pypiper.WAIT_FLAG` | ثابت |
| `بيبيبير_أعلام_FAIL_FLAG` | `pypiper.flags.FAIL_FLAG` | ثابت |
| `بيبيبير_أعلام_PAUSE_FLAG` | `pypiper.flags.PAUSE_FLAG` | ثابت |
| `بيبيبير_أعلام_RUN_FLAG` | `pypiper.flags.RUN_FLAG` | ثابت |
| `بيبيبير_أعلام_WAIT_FLAG` | `pypiper.flags.WAIT_FLAG` | ثابت |
| `بيبيبير_أعلام_كومبليت_FLAG` | `pypiper.flags.COMPLETE_FLAG` | ثابت |
| `بيبيبير_كومبليت_FLAG` | `pypiper.COMPLETE_FLAG` | ثابت |
| `بيبيبير_كونست_STAGE_NAME_SPACE_ريبلاسيمينت` | `pypiper.const.STAGE_NAME_SPACE_REPLACEMENT` | ثابت |
| `بيبيبير_كونست_افتراضي_عينة_NAME` | `pypiper.const.DEFAULT_SAMPLE_NAME` | ثابت |
| `بيبيبير_كونست_بيبيلين_تشيكبوينت_ديليميتير` | `pypiper.const.PIPELINE_CHECKPOINT_DELIMITER` | ثابت |
| `بيبيبير_كونست_تشيكبوينت_يكستينسيون` | `pypiper.const.CHECKPOINT_EXTENSION` | ثابت |
| `بيبيبير_ماناجير_FAIL_FLAG` | `pypiper.manager.FAIL_FLAG` | ثابت |
| `بيبيبير_ماناجير_LOCK_بريفيكس` | `pypiper.manager.LOCK_PREFIX` | ثابت |
| `بيبيبير_ماناجير_PAUSE_FLAG` | `pypiper.manager.PAUSE_FLAG` | ثابت |
| `بيبيبير_ماناجير_RUN_FLAG` | `pypiper.manager.RUN_FLAG` | ثابت |
| `بيبيبير_ماناجير_WAIT_FLAG` | `pypiper.manager.WAIT_FLAG` | ثابت |
| `بيبيبير_ماناجير_افتراضي_عينة_NAME` | `pypiper.manager.DEFAULT_SAMPLE_NAME` | ثابت |
| `بيبيبير_ماناجير_كومبليت_FLAG` | `pypiper.manager.COMPLETE_FLAG` | ثابت |
| `بيبيبير_ماناجير_لوجفيل_سوفيكس` | `pypiper.manager.LOGFILE_SUFFIX` | ثابت |
| `بيبيبير_وتيلس_PIPE` | `pypiper.utils.PIPE` | ثابت |
| `بيبيبير_وتيلس_STAGE_NAME_SPACE_ريبلاسيمينت` | `pypiper.utils.STAGE_NAME_SPACE_REPLACEMENT` | ثابت |
| `بيبيبير_وتيلس_بيبيلين_تشيكبوينت_ديليميتير` | `pypiper.utils.PIPELINE_CHECKPOINT_DELIMITER` | ثابت |
| `بيبيبير_وتيلس_تشيكبوينت_يكستينسيون` | `pypiper.utils.CHECKPOINT_EXTENSION` | ثابت |
