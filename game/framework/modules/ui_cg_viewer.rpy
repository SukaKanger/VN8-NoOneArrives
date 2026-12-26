# ============================================================
#  CG 全屏查看器（P0）。右上三钮：动态 / 静态 / 隐藏GUI；默认静态。
#  动态资源缺失置灰不报错；16:9 裁切+焦点，20:9 contain 全画幅。
#  焦点表 WORK_CG_FOCUS：left/center/right = 源图左裁 0/240/480 px。
# ============================================================

init offset = 2

init python:

    def fv_cg_static_path(cid):
        return "images/cg/%s.png" % cid

    def fv_cg_motion_path(cid):
        for ext in ("webm", "mp4"):
            p = "images/cg_motion/%s.%s" % (cid, ext)
            try:
                if renpy.loadable(p):
                    return p
            except Exception:
                pass
        return "images/cg_motion/%s.webm" % cid
    def fv_cg_has_motion(cid):
        for ext in ("webm", "mp4"):
            try:
                if renpy.loadable("images/cg_motion/%s.%s" % (cid, ext)):
                    return True
            except Exception:
                pass
        return False
    def fv_cg_focus_x(cid):
        table = getattr(store, "WORK_CG_FOCUS", {}) or {}
        entry = table.get(cid, ("center", ""))
        f = entry[0] if isinstance(entry, (tuple, list)) else entry
        if f == "left":
            return 0
        if f == "right":
            return 480
        if f == "center":
            return 240
        try:
            return min(480, max(0, int(f)))
        except Exception:
            return 240

    def fv_cg_focus_reason(cid):
        table = getattr(store, "WORK_CG_FOCUS", {}) or {}
        entry = table.get(cid, ("center", ""))
        return entry[1] if isinstance(entry, (tuple, list)) and len(entry) > 1 else ""


screen fv_cg_viewer(cg, v_gui=True):

    default v_mode = "static"

    $ has_motion = fv_cg_has_motion(cg)
    $ tier = fw_canvas_tier()
    $ fx = fv_cg_focus_x(cg)

    add Solid("#000000")

    if v_mode == "motion" and has_motion:
        add cg + "_motion":
            xysize (FV_VIEW_W, FV_VIEW_H)
            fit "contain"
            xalign 0.5
            yalign 0.5
    elif tier == "16:9":
        add Transform(fv_cg_static_path(cg),
                      crop=(fx, 0, 1920, 1080),
                      xysize=(FV_VIEW_W, FV_VIEW_H),
                      xalign=0.5, yalign=0.5)
    elif tier == "20:9":
        add Transform(fv_cg_static_path(cg),
                      xysize=(FV_VIEW_W, FV_VIEW_H),
                      fit="contain",
                      xalign=0.5, yalign=0.5)
    else:
        add Transform(fv_cg_static_path(cg),
                      xysize=(FV_VIEW_W, FV_VIEW_H),
                      fit="cover",
                      xalign=0.5, yalign=0.5)

    if v_gui:

        hbox:
            xalign 1.0
            xoffset -int(fw_margin_x())
            ypos int(fw_margin_y())
            spacing 12

            textbutton ("动态" if has_motion else "动态（待补）"):
                style "vn3_btn"
                text_style "vn3_btn_text"
                sensitive has_motion
                if has_motion:
                    action SetScreenVariable("v_mode", "motion")
                else:
                    action Notify("动态 CG 待补")

            textbutton "静态":
                style "vn3_btn"
                text_style "vn3_btn_text"
                action SetScreenVariable("v_mode", "static")

            textbutton "隐藏GUI":
                style "vn3_btn"
                text_style "vn3_btn_text"
                action SetScreenVariable("v_gui", False)

    else:

        button:
            xfill True
            yfill True
            background None
            action SetScreenVariable("v_gui", True)

    key "K_ESCAPE" action Hide("fv_cg_viewer")
    key "mouseup_3" action Hide("fv_cg_viewer")
