"""مولّد تلقائياً — مكتبة gravity لـ APL.

مكتبة gravity للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية gravity، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAVITY_FUNCS = {
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير": "gravity.config_manager.ConfigManager",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_2": "gravity.config_manager.config_manager",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_إنشاء_ديناميك_هاندلير_سيرفيسيس": "gravity.config_manager.ConfigManager.create_dynamic_handler_services",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_إنشاء_ستاتيك_هاندلير_سيرفيسيس": "gravity.config_manager.ConfigManager.create_static_handler_services",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_اوتو_حمّل": "gravity.config_manager.ConfigManager.auto_load",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_جلب_إعداد": "gravity.config_manager.ConfigManager.get_config",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_جلب_جوب_إعداد": "gravity.config_manager.ConfigManager.get_job_config",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_جلب_كونفيجس": "gravity.config_manager.ConfigManager.get_configs",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_جلب_كونفيجوريد_سيرفيك_ناميس": "gravity.config_manager.ConfigManager.get_configured_service_names",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_جلب_كونفيجوريد_فيليس": "gravity.config_manager.ConfigManager.get_configured_files",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_جلب_كونفيجوريد_ينستانك_ناميس": "gravity.config_manager.ConfigManager.get_configured_instance_names",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_حمّل_إعداد_ملف": "gravity.config_manager.ConfigManager.load_config_file",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_هل_لوديد": "gravity.config_manager.ConfigManager.is_loaded",
    "جرافيتي_إعداد_ماناجير_إعداد_ماناجير_يكسباند_هاندليرس": "gravity.config_manager.ConfigManager.expand_handlers",
    "جرافيتي_بروسيس_ماناجير_أساس_بروسيس_ماناجير": "gravity.process_manager.BaseProcessManager",
    "جرافيتي_بروسيس_ماناجير_أساس_بروسيس_ماناجير_إيقاف": "gravity.process_manager.BaseProcessManager.stop",
    "جرافيتي_بروسيس_ماناجير_أساس_بروسيس_ماناجير_بدء": "gravity.process_manager.BaseProcessManager.start",
    "جرافيتي_بروسيس_ماناجير_أساس_بروسيس_ماناجير_بم": "gravity.process_manager.BaseProcessManager.pm",
    "جرافيتي_بروسيس_ماناجير_أساس_بروسيس_ماناجير_تيرمينات": "gravity.process_manager.BaseProcessManager.terminate",
    "جرافيتي_بروسيس_ماناجير_أساس_بروسيس_ماناجير_جراسيفول": "gravity.process_manager.BaseProcessManager.graceful",
    "جرافيتي_بروسيس_ماناجير_أساس_بروسيس_ماناجير_حدّث": "gravity.process_manager.BaseProcessManager.update",
    "جرافيتي_بروسيس_ماناجير_أساس_بروسيس_ماناجير_ريستارت": "gravity.process_manager.BaseProcessManager.restart",
    "جرافيتي_بروسيس_ماناجير_أساس_بروسيس_ماناجير_ستاتوس": "gravity.process_manager.BaseProcessManager.status",
    "جرافيتي_بروسيس_ماناجير_أساس_بروسيس_ماناجير_شوتدون": "gravity.process_manager.BaseProcessManager.shutdown",
    "جرافيتي_بروسيس_ماناجير_أساس_بروسيس_ماناجير_فولو": "gravity.process_manager.BaseProcessManager.follow",
    "جرافيتي_بروسيس_ماناجير_أساس_بروسيس_يكسيكوتيون_ينفيرونمينت": "gravity.process_manager.BaseProcessExecutionEnvironment",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير": "gravity.process_manager.process_manager",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير_راوتير": "gravity.process_manager.ProcessManagerRouter",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير_راوتير_إيقاف": "gravity.process_manager.ProcessManagerRouter.stop",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير_راوتير_بدء": "gravity.process_manager.ProcessManagerRouter.start",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير_راوتير_بم": "gravity.process_manager.ProcessManagerRouter.pm",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير_راوتير_تيرمينات": "gravity.process_manager.ProcessManagerRouter.terminate",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير_راوتير_جراسيفول": "gravity.process_manager.ProcessManagerRouter.graceful",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير_راوتير_حدّث": "gravity.process_manager.ProcessManagerRouter.update",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير_راوتير_ريستارت": "gravity.process_manager.ProcessManagerRouter.restart",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير_راوتير_ستاتوس": "gravity.process_manager.ProcessManagerRouter.status",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير_راوتير_شوتدون": "gravity.process_manager.ProcessManagerRouter.shutdown",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير_راوتير_فولو": "gravity.process_manager.ProcessManagerRouter.follow",
    "جرافيتي_بروسيس_ماناجير_بروسيس_ماناجير_راوتير_يكسيك": "gravity.process_manager.ProcessManagerRouter.exec",
    "جرافيتي_بروسيس_ماناجير_بروسيس_يكسيكوتور": "gravity.process_manager.ProcessExecutor",
    "جرافيتي_بروسيس_ماناجير_بروسيس_يكسيكوتور_يكسيك": "gravity.process_manager.ProcessExecutor.exec",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروجرام": "gravity.process_manager.supervisor.SupervisorProgram",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروجرام_ناميس": "gravity.process_manager.supervisor.supervisor_program_names",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروسيس_ماناجير": "gravity.process_manager.supervisor.SupervisorProcessManager",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروسيس_ماناجير_إيقاف": "gravity.process_manager.supervisor.SupervisorProcessManager.stop",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروسيس_ماناجير_بدء": "gravity.process_manager.supervisor.SupervisorProcessManager.start",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروسيس_ماناجير_بم": "gravity.process_manager.supervisor.SupervisorProcessManager.pm",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروسيس_ماناجير_تيرمينات": "gravity.process_manager.supervisor.SupervisorProcessManager.terminate",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروسيس_ماناجير_جراسيفول": "gravity.process_manager.supervisor.SupervisorProcessManager.graceful",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروسيس_ماناجير_حدّث": "gravity.process_manager.supervisor.SupervisorProcessManager.update",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروسيس_ماناجير_ريستارت": "gravity.process_manager.supervisor.SupervisorProcessManager.restart",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروسيس_ماناجير_ستاتوس": "gravity.process_manager.supervisor.SupervisorProcessManager.status",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروسيس_ماناجير_سوبيرفيسوركتل": "gravity.process_manager.supervisor.SupervisorProcessManager.supervisorctl",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروسيس_ماناجير_شوتدون": "gravity.process_manager.supervisor.SupervisorProcessManager.shutdown",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسور_بروسيس_ماناجير_فولو": "gravity.process_manager.supervisor.SupervisorProcessManager.follow",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_بروسيس_ماناجير": "gravity.process_manager.systemd.SystemdProcessManager",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_بروسيس_ماناجير_إيقاف": "gravity.process_manager.systemd.SystemdProcessManager.stop",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_بروسيس_ماناجير_بدء": "gravity.process_manager.systemd.SystemdProcessManager.start",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_بروسيس_ماناجير_بم": "gravity.process_manager.systemd.SystemdProcessManager.pm",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_بروسيس_ماناجير_تيرمينات": "gravity.process_manager.systemd.SystemdProcessManager.terminate",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_بروسيس_ماناجير_جراسيفول": "gravity.process_manager.systemd.SystemdProcessManager.graceful",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_بروسيس_ماناجير_حدّث": "gravity.process_manager.systemd.SystemdProcessManager.update",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_بروسيس_ماناجير_ريستارت": "gravity.process_manager.systemd.SystemdProcessManager.restart",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_بروسيس_ماناجير_ستاتوس": "gravity.process_manager.systemd.SystemdProcessManager.status",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_بروسيس_ماناجير_شوتدون": "gravity.process_manager.systemd.SystemdProcessManager.shutdown",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_بروسيس_ماناجير_فولو": "gravity.process_manager.systemd.SystemdProcessManager.follow",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_سيرفيك": "gravity.process_manager.systemd.SystemdService",
    "جرافيتي_بروسيس_ماناجير_مولتيبروسيسينج_مولتيبروسيسينج_بروسيس_ماناجير": "gravity.process_manager.multiprocessing.MultiprocessingProcessManager",
    "جرافيتي_بروسيس_ماناجير_مولتيبروسيسينج_مولتيبروسيسينج_بروسيس_ماناجير_إيقاف": "gravity.process_manager.multiprocessing.MultiprocessingProcessManager.stop",
    "جرافيتي_بروسيس_ماناجير_مولتيبروسيسينج_مولتيبروسيسينج_بروسيس_ماناجير_بدء": "gravity.process_manager.multiprocessing.MultiprocessingProcessManager.start",
    "جرافيتي_بروسيس_ماناجير_مولتيبروسيسينج_مولتيبروسيسينج_بروسيس_ماناجير_بم": "gravity.process_manager.multiprocessing.MultiprocessingProcessManager.pm",
    "جرافيتي_بروسيس_ماناجير_مولتيبروسيسينج_مولتيبروسيسينج_بروسيس_ماناجير_تيرمينات": "gravity.process_manager.multiprocessing.MultiprocessingProcessManager.terminate",
    "جرافيتي_بروسيس_ماناجير_مولتيبروسيسينج_مولتيبروسيسينج_بروسيس_ماناجير_جراسيفول": "gravity.process_manager.multiprocessing.MultiprocessingProcessManager.graceful",
    "جرافيتي_بروسيس_ماناجير_مولتيبروسيسينج_مولتيبروسيسينج_بروسيس_ماناجير_حدّث": "gravity.process_manager.multiprocessing.MultiprocessingProcessManager.update",
    "جرافيتي_بروسيس_ماناجير_مولتيبروسيسينج_مولتيبروسيسينج_بروسيس_ماناجير_ريستارت": "gravity.process_manager.multiprocessing.MultiprocessingProcessManager.restart",
    "جرافيتي_بروسيس_ماناجير_مولتيبروسيسينج_مولتيبروسيسينج_بروسيس_ماناجير_ستاتوس": "gravity.process_manager.multiprocessing.MultiprocessingProcessManager.status",
    "جرافيتي_بروسيس_ماناجير_مولتيبروسيسينج_مولتيبروسيسينج_بروسيس_ماناجير_شوتدون": "gravity.process_manager.multiprocessing.MultiprocessingProcessManager.shutdown",
    "جرافيتي_بروسيس_ماناجير_مولتيبروسيسينج_مولتيبروسيسينج_بروسيس_ماناجير_فولو": "gravity.process_manager.multiprocessing.MultiprocessingProcessManager.follow",
    "جرافيتي_حالة_إعداد_ملف": "gravity.state.ConfigFile",
    "جرافيتي_حالة_إعداد_ملف_جلب_سيرفيسيس": "gravity.state.ConfigFile.get_services",
    "جرافيتي_حالة_إعداد_ملف_جلب_سيرفيك": "gravity.state.ConfigFile.get_service",
    "جرافيتي_حالة_جالاكسي_TUSD_سيرفيك": "gravity.state.GalaxyTUSDService",
    "جرافيتي_حالة_جالاكسي_TUSD_سيرفيك_موديل_بوست_ينيت": "gravity.state.GalaxyTUSDService.model_post_init",
    "جرافيتي_حالة_جالاكسي_جكس_يت_بروكسي_سيرفيك": "gravity.state.GalaxyGxItProxyService",
    "جرافيتي_حالة_جالاكسي_جكس_يت_بروكسي_سيرفيك_موديل_بوست_ينيت": "gravity.state.GalaxyGxItProxyService.model_post_init",
    "جرافيتي_حالة_جالاكسي_جونيكورن_سيرفيك": "gravity.state.GalaxyGunicornService",
    "جرافيتي_حالة_جالاكسي_جونيكورن_سيرفيك_موديل_بوست_ينيت": "gravity.state.GalaxyGunicornService.model_post_init",
    "جرافيتي_حالة_جالاكسي_جونيكورن_سيرفيك_هل_ريدي": "gravity.state.GalaxyGunicornService.is_ready",
    "جرافيتي_حالة_جالاكسي_ريبورتس_سيرفيك": "gravity.state.GalaxyReportsService",
    "جرافيتي_حالة_جالاكسي_ريبورتس_سيرفيك_موديل_بوست_ينيت": "gravity.state.GalaxyReportsService.model_post_init",
    "جرافيتي_حالة_جالاكسي_ستاندالون_سيرفيك": "gravity.state.GalaxyStandaloneService",
    "جرافيتي_حالة_جالاكسي_ستاندالون_سيرفيك_جلب_كوماند_ارجومينتس": "gravity.state.GalaxyStandaloneService.get_command_arguments",
    "جرافيتي_حالة_جالاكسي_ستاندالون_سيرفيك_موديل_بوست_ينيت": "gravity.state.GalaxyStandaloneService.model_post_init",
    "جرافيتي_حالة_جالاكسي_سيليري_بيت_سيرفيك": "gravity.state.GalaxyCeleryBeatService",
    "جرافيتي_حالة_جالاكسي_سيليري_بيت_سيرفيك_موديل_بوست_ينيت": "gravity.state.GalaxyCeleryBeatService.model_post_init",
    "جرافيتي_حالة_جالاكسي_سيليري_سيرفيك": "gravity.state.GalaxyCeleryService",
    "جرافيتي_حالة_جالاكسي_سيليري_سيرفيك_موديل_بوست_ينيت": "gravity.state.GalaxyCeleryService.model_post_init",
    "جرافيتي_حالة_جراسيفول_ميثود": "gravity.state.GracefulMethod",
    "جرافيتي_حالة_رولينج_ريستارتابل_سيرفيك": "gravity.state.RollingRestartableService",
    "جرافيتي_حالة_رولينج_ريستارتابل_سيرفيك_هل_ريدي": "gravity.state.RollingRestartableService.is_ready",
    "جرافيتي_حالة_ريلاتيف_إلى_جالاكسي_روت": "gravity.state.relative_to_galaxy_root",
    "جرافيتي_حالة_سيرفيك": "gravity.state.Service",
    "جرافيتي_حالة_سيرفيك_جلب_كوماند_ارجومينتس": "gravity.state.Service.get_command_arguments",
    "جرافيتي_حالة_سيرفيك_سيرفيسيس_يف_ينابليد": "gravity.state.Service.services_if_enabled",
    "جرافيتي_حالة_سيرفيك_فور_سيرفيك_نوع": "gravity.state.service_for_service_type",
    "جرافيتي_حالة_سيرفيك_قائمة": "gravity.state.ServiceList",
    "جرافيتي_حالة_سيرفيك_قائمة_جلب_سيرفيك_ينستانك": "gravity.state.ServiceList.get_service_instance",
    "جرافيتي_حالة_سيرفيك_قائمة_رولينج_ريستارت": "gravity.state.ServiceList.rolling_restart",
    "جرافيتي_خيارات_إعداد_ملف_خيار": "gravity.options.config_file_option",
    "جرافيتي_خيارات_حالة_دير_خيار": "gravity.options.state_dir_option",
    "جرافيتي_خيارات_ديبوج_خيار": "gravity.options.debug_option",
    "جرافيتي_خيارات_ريكويريد_إعداد_ارج": "gravity.options.required_config_arg",
    "جرافيتي_خيارات_سينجل_وسير_خيار": "gravity.options.single_user_option",
    "جرافيتي_خيارات_نو_سجل_خيار": "gravity.options.no_log_option",
    "جرافيتي_خيارات_وسير_نمط_خيار": "gravity.options.user_mode_option",
    "جرافيتي_خيارات_ينستانسيس_سيرفيسيس_ارج": "gravity.options.instances_services_arg",
    "جرافيتي_سيتينجس_اب_سيرفير": "gravity.settings.AppServer",
    "جرافيتي_سيتينجس_بروسيس_بروبيرتي": "gravity.settings.process_property",
    "جرافيتي_سيتينجس_بروسيس_ماناجير": "gravity.settings.ProcessManager",
    "جرافيتي_سيتينجس_بول": "gravity.settings.Pool",
    "جرافيتي_سيتينجس_توسد_سيتينجس": "gravity.settings.TusdSettings",
    "جرافيتي_سيتينجس_جكس_يت_بروكسي_سيتينجس": "gravity.settings.GxItProxySettings",
    "جرافيتي_سيتينجس_جونيكورن_سيتينجس": "gravity.settings.GunicornSettings",
    "جرافيتي_سيتينجس_ريبورتس_سيتينجس": "gravity.settings.ReportsSettings",
    "جرافيتي_سيتينجس_سجل_ليفيل": "gravity.settings.LogLevel",
    "جرافيتي_سيتينجس_سيتينجس": "gravity.settings.Settings",
    "جرافيتي_سيتينجس_سيتينجس_إلى_عينة": "gravity.settings.settings_to_sample",
    "جرافيتي_سيتينجس_سيرفيك_كوماند_ستيل": "gravity.settings.ServiceCommandStyle",
    "جرافيتي_سيتينجس_سيليري_سيتينجس": "gravity.settings.CelerySettings",
    "جرافيتي_سيتينجس_لاشيء_إلى_افتراضي": "gravity.settings.none_to_default",
    "جرافيتي_كلي_اسم_إلى_كوماند": "gravity.cli.name_to_command",
    "جرافيتي_كلي_جرافيتي_CLI": "gravity.cli.GravityCLI",
    "جرافيتي_كلي_جرافيتي_CLI_جلب_كوماند": "gravity.cli.GravityCLI.get_command",
    "جرافيتي_كلي_جرافيتي_CLI_قائمة_كوماندس": "gravity.cli.GravityCLI.list_commands",
    "جرافيتي_كلي_ضبط_ديبوج": "gravity.cli.set_debug",
    "جرافيتي_كلي_قائمة_كمدس": "gravity.cli.list_cmds",
    "جرافيتي_وتيل_ريكورسيف_حدّث": "gravity.util.recursive_update",
    "جرافيتي_وتيل_هتب_تشيك": "gravity.util.http_check",
    "جرافيتي_وتيل_هل_روت": "gravity.util.is_root",
    "جرافيتي_وتيل_وهيتش": "gravity.util.which",
    "جرافيتي_يو_استثناء": "gravity.io.exception",
    "جرافيتي_يو_خطأ": "gravity.io.error",
    "جرافيتي_يو_ديبوج": "gravity.io.debug",
    "جرافيتي_يو_معلومات": "gravity.io.info",
    "جرافيتي_يو_وارن": "gravity.io.warn",
}

GRAVITY_CONSTS = {
    "جرافيتي_بروسيس_ماناجير_افتراضي_ينستانك_NAME": "gravity.process_manager.DEFAULT_INSTANCE_NAME",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_افتراضي_STATE_DIR": "gravity.process_manager.supervisor.DEFAULT_STATE_DIR",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_افتراضي_سوبيرفيسور_سوكيت_PATH": "gravity.process_manager.supervisor.DEFAULT_SUPERVISOR_SOCKET_PATH",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسورد_CONF_تيمبلات": "gravity.process_manager.supervisor.SUPERVISORD_CONF_TEMPLATE",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسورد_GROUP_تيمبلات": "gravity.process_manager.supervisor.SUPERVISORD_GROUP_TEMPLATE",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسورد_START_مهلة": "gravity.process_manager.supervisor.SUPERVISORD_START_TIMEOUT",
    "جرافيتي_بروسيس_ماناجير_سوبيرفيسور_سوبيرفيسورد_سيرفيك_تيمبلات": "gravity.process_manager.supervisor.SUPERVISORD_SERVICE_TEMPLATE",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_تارجيت_HASH_RE": "gravity.process_manager.systemd.SYSTEMD_TARGET_HASH_RE",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_تارجيت_تيمبلات": "gravity.process_manager.systemd.SYSTEMD_TARGET_TEMPLATE",
    "جرافيتي_بروسيس_ماناجير_سيستيمد_سيستيمد_سيرفيك_تيمبلات": "gravity.process_manager.systemd.SYSTEMD_SERVICE_TEMPLATE",
    "جرافيتي_حالة_جراسيفول_ميثود_NONE": "gravity.state.GracefulMethod.NONE",
    "جرافيتي_حالة_جراسيفول_ميثود_افتراضي": "gravity.state.GracefulMethod.DEFAULT",
    "جرافيتي_حالة_جراسيفول_ميثود_رولينج": "gravity.state.GracefulMethod.ROLLING",
    "جرافيتي_حالة_جراسيفول_ميثود_سيغوب": "gravity.state.GracefulMethod.SIGHUP",
    "جرافيتي_حالة_سيليري_BEAT_DB_فيلينام": "gravity.state.CELERY_BEAT_DB_FILENAME",
    "جرافيتي_سيتينجس_GX_IT_PROXY_MIN_فيرسيون": "gravity.settings.GX_IT_PROXY_MIN_VERSION",
    "جرافيتي_سيتينجس_افتراضي_ينستانك_NAME": "gravity.settings.DEFAULT_INSTANCE_NAME",
    "جرافيتي_يو_DEBUG": "gravity.io.DEBUG",
}

IMPORT_MODULES = ['gravity', 'gravity.cli', 'gravity.config_manager', 'gravity.io', 'gravity.options', 'gravity.process_manager', 'gravity.process_manager.multiprocessing', 'gravity.process_manager.supervisor', 'gravity.process_manager.systemd', 'gravity.settings', 'gravity.state', 'gravity.util']
IMPORT_CHECK = r"(?<![\w.])(?:gravity)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAVITY_HELP = [
    "# gravity - مكتبة gravity للغة APL",
]

_GRAVITY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _gravity_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAVITY_CONSTS:
        return GRAVITY_CONSTS[word]
    if word in GRAVITY_FUNCS:
        return GRAVITY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAVITY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAVITY_TOKEN.sub(_gravity_replace, text)
