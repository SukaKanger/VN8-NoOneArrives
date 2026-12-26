# ============================================================================
#  FluffVN shared UI · 版本号单一真值
#  ----------------------------------------------------------------------------
#  防坑 #2：版本号只允许这一处真值。
#    · 运行时 config.version / build.version 由下面常量拼合，禁止在别处另写；
#    · 各部工程可在 work/00_work_config.rpy 用 WORK_VERSION_* 覆盖档位；
#      未覆盖时回退下面的缺省值。改版本只改 WORK_VERSION_*（或本文件缺省值）。
# ============================================================================

init -6 python:

    def _fv_version_int(name, default):
        v = getattr(store, name, None)
        try:
            return int(v)
        except Exception:
            return default

    # ---- 常量（作品侧用 WORK_VERSION_* 覆盖；未覆盖回退缺省）----
    FV_VERSION_MAJOR    = _fv_version_int("WORK_VERSION_MAJOR", 1)
    FV_VERSION_YEAR     = _fv_version_int("WORK_VERSION_YEAR", 2026)
    FV_VERSION_CHAPTERS = _fv_version_int("WORK_VERSION_CHAPTERS", 1)
    FV_VERSION_PATCH    = _fv_version_int("WORK_VERSION_PATCH", 0)
    FV_VERSION_STAGE    = getattr(store, "WORK_VERSION_STAGE", "Demo") or "Demo"

    # ---- 拼合（不要手改）----
    # 内部版本：大版本(1位) + 年份(4位) + 补丁号(4位)，如 1.28.1 -> "120260001"
    # 2026-12-18（r9 / GLM-5.3 评审迭代）：旧公式 %04d%04d 不含大版本，版本线升到 1.x 后
    # 内部号会比 0.x 末版还小（回退）；含大版本后保持单调递增。
    FV_VERSION_INTERNAL = ("%d%04d%04d" % (FV_VERSION_MAJOR, FV_VERSION_YEAR, FV_VERSION_PATCH))
    config.version = "%d.%d.%d-%s" % (
        FV_VERSION_MAJOR,
        FV_VERSION_CHAPTERS,
        FV_VERSION_PATCH,
        FV_VERSION_STAGE,
    )

    # 引擎标识（FluffVN = 内部项目编号 ProjV1，沿用母版双版本号规则）
    FV_ENGINE_NAME    = "FluffVN"
    FV_ENGINE_VERSION = "1.2.0-beta"
    FV_ENGINE_INTERNAL = "20260014"
    FV_ENGINE_TAGLINE = "深度定制视觉小说引擎"


init python:

    # 构建用纯数字点分版本（Android versionName 必须数字点分，不带阶段后缀）
    build.version = "%d.%d.%d" % (
        FV_VERSION_MAJOR,
        FV_VERSION_CHAPTERS,
        FV_VERSION_PATCH,
    )
