# 本部 BGM 槽（第三方 CC0 1.0 素材，素材自身许可；项目本体为 MIT，台账见 qa 音乐授权台账 csv）
# 2026-12-11 BGM 重做：槽位按 主菜单/日常/悬疑调查/紧张/情感/不安/结局 重排；
# music 通道统一 volume 0.55，fade 分档（常规 1.5 / 冲击 0.6 / 收束 2.0）；voice 通道不动。
init offset = 1

default vn3_bgm_key = None
default vn3_last_bgm_error = None

define audio.bgm_title = "audio/bgm/bgm_menu.mp3"
define audio.bgm_day = "audio/bgm/bgm_day.ogg"
define audio.bgm_investigate = "audio/bgm/bgm_investigate.ogg"
define audio.bgm_tension = "audio/bgm/bgm_tension.mp3"
define audio.bgm_emotional = "audio/bgm/bgm_emotional.ogg"
define audio.bgm_dread = "audio/bgm/bgm_dread.mp3"
define audio.bgm_ending = "audio/bgm/bgm_ending.ogg"
define audio.bgm_night = "audio/bgm/bgm_night.ogg"
define audio.bgm_standoff = "audio/bgm/bgm_standoff.mp3"
define audio.bgm_chase = "audio/bgm/bgm_chase.mp3"

init python:
    VN3_BGM = {
        # —— 新槽位（本部切片，CC0 1.0 免署名可商用）——
        "title": "audio/bgm/bgm_menu.mp3",          # 主菜单 · Spacetime
        "day": "audio/bgm/bgm_day.ogg",             # 日常/待车 · forest
        "investigate": "audio/bgm/bgm_investigate.ogg",  # 悬疑/调查 · Dark Ambience Loop
        "night": "audio/bgm/bgm_night.ogg",         # 夜间/空站台/独处 · 42b4b
        "tension": "audio/bgm/bgm_tension.mp3",     # 紧张/对峙 · battleThemeA
        "standoff": "audio/bgm/bgm_standoff.mp3",   # 对峙/检票冲突 · prepare_your_swords
        "chase": "audio/bgm/bgm_chase.mp3",         # 追逼/逼近/高潮前压 · DST-TowerDefenseTheme_1
        "emotional": "audio/bgm/bgm_emotional.ogg", # 情感/孤独 · bleeding_out2_2
        "dread": "audio/bgm/bgm_dread.mp3",         # 不安/逼近 · CrEEP_0
        "ending_true": "audio/bgm/bgm_ending.ogg",  # 真结局 · Dark_Rainy_Night_ambience
        "ending_hidden": "audio/bgm/bgm_emotional.ogg",  # 隐藏结局 · bleeding_out2_2
        "ending_bad": "audio/bgm/bgm_dread.mp3",    # 坏结局 · CrEEP_0
        # —— 旧槽位别名（兼容历史调用，指向最近新槽）——
        "ending": "audio/bgm/bgm_ending.ogg",
        "ending2": "audio/bgm/bgm_emotional.ogg",
        "swords": "audio/bgm/bgm_standoff.mp3",
        "searching": "audio/bgm/bgm_investigate.ogg",
        "prowler": "audio/bgm/bgm_investigate.ogg",
        "towerdefense": "audio/bgm/bgm_chase.mp3",
        "standoff1": "audio/bgm/bgm_standoff.mp3",
        "standoff2": "audio/bgm/bgm_standoff.mp3",
        "standoff3": "audio/bgm/bgm_standoff.mp3",
        "grief1": "audio/bgm/bgm_emotional.ogg",
        "grief2": "audio/bgm/bgm_emotional.ogg",
        "grief3": "audio/bgm/bgm_emotional.ogg",
    }

    # fade 分档：常规 1.5 / 冲击 0.6（fadeout 0.8）/ 收束 2.0；music 通道 volume 0.55（0.5~0.6）。
    def vn3_bgm(key, fade=1.5, fadeout=None, volume=0.55):
        path = VN3_BGM.get(key, key)
        if not path or not renpy.loadable(path):
            store.vn3_last_bgm_error = "not loadable: %s" % path
            return False
        store.vn3_bgm_key = key
        store.vn3_last_bgm_error = None
        cur = renpy.audio.music.get_playing(channel="music")
        if cur and str(cur).endswith(os.path.basename(path)):
            return True
        fo = fadeout if fadeout is not None else fade
        renpy.audio.music.play(path, channel="music", loop=True,
                               fadein=fade, fadeout=fo, relative_volume=volume)
        return True

    def vn3_bgm_resume():
        key = getattr(store, "vn3_bgm_key", None)
        return vn3_bgm(key, 0.0) if key else False

    def vn3_bgm_stop(fade=1.5):
        try:
            if renpy.audio.music.get_playing(channel="music"):
                renpy.audio.music.stop(channel="music", fadeout=fade)
            return True
        except Exception:
            return False


label after_load:
    $ vn3_bgm_resume()
    return
