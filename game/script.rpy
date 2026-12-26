# GENERATED FROM engine_ui
# source: engine_ui/templates/script.rpy
# engine_rev: 61f0efffba  materialized: 2026-11-29T07:56:10Z
# 禁止在本工程本地编辑样式 / 点位；改动请回引擎单一真源。

# ============================================================
#  FluffVN 引擎 · 极简演示入口（非剧情正文）
#  ------------------------------------------------------------
#  · 仅用于引擎 / 皮肤自检：一段对白 + 一处选项；
#  · 剧情正文由各作品工程在接入期替换本文件；
# ============================================================

init python:
    import os
    config.keymap["self_voicing"] = []
    # b_gallery 修复：去掉全量预填；旧演示版白名单按版本号清一次，之后只随正文 fv_unlock_cg 累积。
    if getattr(persistent, "fv_cg_bag_v1", None) is None:
        persistent.vn8_cg = set()
        persistent.fv_cg_bag_v1 = True



default persistent.vn8_window_migrated_v4 = False
default alpha_branch = ""


label before_main_menu:
    # b_gallery 修复：鉴赏页不再预填解锁；解锁进度随正文 fv_unlock_cg 累积（口径见 cg_vn8_ledger.rpy）。
    return


label splashscreen:

    $ preferences.self_voicing = False
    if not persistent.vn8_window_migrated_v4:
        $ preferences.fullscreen = False
        $ preferences.maximized = False
        $ persistent.vn8_window_migrated_v4 = True

    if not preferences.text_cps or preferences.text_cps > 80:
        $ preferences.text_cps = 28

    # S1 制作方白卡 → S2 引擎白卡 → S3 加载屏（时长沿用母版启动序列口径）
    show screen prod_card
    with None
    $ renpy.pause(0.5, hard=True)
    hide screen prod_card

    show screen fv_splash
    with Dissolve(0.6)
    $ renpy.pause(0.5, hard=True)
    hide screen fv_splash

    call fv_preload_run


    return




# ---------- Alpha 最小可玩闭环（到站前第一段） ----------

label start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    $ vn3_apply_player_name()
    $ vn3_unlock_chapter("ch01")
    $ vn3_stage_reset()

    # 正文入口：进入第一章。原 Alpha 到站前第一段探针完整保留于 vn8_legacy_start（未删除，备查）。
    jump vn8_ch01


label vn8_legacy_start:

    # P0 三门槛：免责同意 → 取名 → 开局设置（共享组件 ui_p0_opening.rpy）。
    call fv_p0_opening

    $ vn3_apply_player_name()
    $ vn3_unlock_chapter("ch01")

    scene bg vn8_lin_shui_zhan_yu_ye_zhan_tai with Fade(0.5, 0.0, 0.5, color="#000000")
    $ vn3_bgm("dread")
    $ vn3_stage_reset()

    $ vn3_focus("chenglicheng", "serious")
    chenglicheng "末班车晚点了十一分钟。站台上的灯一盏接一盏熄掉，时刻表上却找不到下一站的名字。"

    "风从隧道口灌过来，把站台边缘的旧时刻表吹得哗啦作响。我低头看了一眼手里的车票，终点站那一栏是空的。"

    $ vn3_focus("qizhiyuan", "neutral")
    qizhiyuan "别一直盯着站牌。这趟车靠的站，和牌子上写的对不上——你是先留在站台等它进站，还是跟我去车厢那头看看？"

    menu:
        "先留在站台，等下一班车进站。":
            jump branch_platform
        "跟他去车厢那头，先查清楚方向。":
            jump branch_carriage


label branch_platform:

    $ alpha_branch = "platform"
    $ vn3_focus("chenglicheng", "surprised")
    chenglicheng "我退回站台立柱旁。列车进站的灯光从隧道深处漫上来，可没有一节车厢的门朝这边打开。"
    "我把车票攥紧了些，决定先记住这一站的灯光和编号，再谈下一步往哪边走。"
    jump alpha_epilogue


label branch_carriage:

    $ alpha_branch = "carriage"
    scene bg vn8_san_hao_ying_zuo_che_xiang with Fade(0.4, 0.0, 0.4, color="#000000")
    $ vn3_focus("qizhiyuan", "confident")
    qizhiyuan "跟上。车厢连接处的登记簿还在，先把谁上了车、谁没下来，一页一页对清楚。"
    "车厢里很静，座椅一排排空着，登记簿摊在连接处的小桌上，纸页被穿堂风掀起一角。"
    jump alpha_epilogue


label alpha_epilogue:

    "这一版只跑通到站前的第一段：两条去向已经分开，后面的站牌、乘客与谜团留待后续章节补完。"
    $ vn3_bgm_stop()
    return

