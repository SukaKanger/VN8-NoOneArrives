# ---------- 舞台立绘（vn3_manifest 代际：manifest 包围盒归一化 + bottom-center）----------
# 口径：185cm ↔ manifest sprite.target_height_px；各角色可见高按身高等比换算；
# 已知角色走 crop + xysize（不叠加 zoom，避免二次缩放）；未知兜底 zoom=src/2048。
# 三人及以上超宽整组等比轻缩，不单独压扁；相邻轮廓间隙 WORK_SPRITE_GAP_PX。
# 20261209 演出层：朝向翻转自动判定 + 显式覆盖、震惊弹动、瞬态表情回落三机制
# （接口与 VN4 样板同口径；剧本侧沿用 vn3_* 名，QA 侧另挂 fv_* 别名）。

init offset = 2

default vn3_speaker = None
default vn3_stage_slots = {}
default vn3_stage_expr = {}

transform vn3_char_focus:
    alpha 1.0
    matrixcolor SaturationMatrix(1.0) * BrightnessMatrix(0.05)

transform vn3_char_dim:
    alpha 1.0
    matrixcolor SaturationMatrix(0.45) * BrightnessMatrix(-0.20) * TintMatrix("#D9E2EC")

transform vn3_speaker_hop:
    easeout 0.12 yoffset -8
    easein 0.16 yoffset 0

init python:

    # === manifest wiring (single source of truth) ===
    # 体型/包围盒/身高/显示名一律从角色 manifest 经 fv_chr_* 引擎 API 读取；
    # 00_work_config.rpy 里的 WORK_SPRITE_NORM / WORK_SPRITE_HEIGHT_CM /
    # WORK_BUST_CROP 等旧表仅保留作冲突审计输入，渲染路径不再读取。
    VN3_SPRITE_NORM = {}
    VN3_SPRITE_HEIGHT_CM = {}
    for _fv_t in fv_chr_ids():
        _fv_bb = fv_chr_bbox(_fv_t)
        if _fv_bb:
            VN3_SPRITE_NORM[_fv_t] = tuple(_fv_bb)
        VN3_SPRITE_HEIGHT_CM[_fv_t] = fv_chr_height_cm(_fv_t)
    _fv_man_chars = (store._fv_manifest or {}).get("characters", {})
    VN3_NAME_TO_TAG = {str(e.get("display_name")): k
                        for k, e in _fv_man_chars.items() if e.get("display_name")}
    if not VN3_NAME_TO_TAG:
        VN3_NAME_TO_TAG = fv_get("name_to_tag") or {}

    VN3_PROTAG_TAGS = {"chenglicheng"}
    VN3_OTHER_ORDER = ["qizhiyuan", "shangguanzhixing", "wenjingchuan", "chenglicheng", "shaozhengping", "yuepeng", "wenshaoting", "yelang"]
    VN3_DEFAULT_EXPR = {t: "neutral" for t in VN3_SPRITE_NORM}

    VN3_SPRITE_SRC = 2048
    VN3_SLOT_Z = {"left": 0, "center": 1, "right": 2}

    # 演出层（perf_20261209）：全作品统一表情键 / 瞬态表情集合 / 回落基准表情。
    # 瞬态表情（如 surprised）在新一句台词开场时自动回落为基准表情，不卡在上一帧。
    VN3_EXPR_KEYS = ["neutral", "angry", "confident", "sad", "surprised", "serious"]
    VN3_TRANSIENT_EXPRS = frozenset(["surprised"])
    VN3_REST_EXPR = "neutral"

    def vn3_expr_normalize(expr):
        """非法 / 未知表情键一律回落基准表情，保证舞台状态可枚举。"""
        if expr in VN3_EXPR_KEYS:
            return expr
        return VN3_REST_EXPR

    def vn3_char_cm(tag):
        ref = float(getattr(store, "WORK_SPRITE_REF_CM", 185) or 185)
        return float(VN3_SPRITE_HEIGHT_CM.get(tag, ref))

    def vn3_target_h(tag):
        # 基准高 / 参照身高读 manifest 的 sprite 块；不再读 WORK_SPRITE_H / REF_CM。
        return fv_chr_target_h(tag)

    def vn3_normalize_tag(tag):
        if tag in VN3_SPRITE_NORM:
            return tag
        if tag and tag.startswith("vn3_") and tag[4:] in VN3_SPRITE_NORM:
            return tag[4:]
        for t in VN3_SPRITE_NORM:
            if tag and tag.startswith(t):
                return t
        return None

    def vn3_alias_tags(tag):
        n = vn3_normalize_tag(tag)
        if not n:
            return [tag]
        fam = [n]
        pre = "vn3_" + n
        if pre != n:
            fam.append(pre)
        return fam

    def vn3_master_entries():
        try:
            sl = renpy.game.context().scene_lists
            return list(sl.layers.get("master", []))
        except Exception:
            return []

    def vn3_hide_family(tag):
        fam = set(vn3_alias_tags(tag))
        for t in fam:
            renpy.hide(t)
        for e in vn3_master_entries():
            if getattr(e, "tag", None) in fam:
                renpy.hide(e.tag)

    def _vn3_order():
        # 主角 + 其余顺次，去重保序。主角若同时列在 OTHER_ORDER 里，
        # 旧写法直接拼接会出现重复条目，布局多占一席、整组偏向一侧，
        # 极端组合下最外侧立绘会贴到画布边缘。
        order = []
        for _t in list(VN3_PROTAG_TAGS) + [t for t in VN3_OTHER_ORDER if t in VN3_SPRITE_NORM]:
            if _t not in order:
                order.append(_t)
        return order

    def vn3_relayout():
        slots = store.vn3_stage_slots
        count = len(slots)
        if count <= 1:
            for t in slots:
                slots[t]["slot"] = "center"
            return
        order = _vn3_order()
        assign = ["center", "right"] if count == 2 else ["left", "center", "right"]
        for t, role in zip(order, assign):
            if t in slots:
                slots[t]["slot"] = role

    def _vn3_natural_size(tag):
        th = vn3_target_h(tag)
        norm = VN3_SPRITE_NORM.get(tag)
        if norm:
            bx, by, bw, bh = norm
            zoom = th / float(bh)
            return (bw * zoom, bh * zoom)
        zoom = th / float(VN3_SPRITE_SRC)
        return (VN3_SPRITE_SRC * zoom, VN3_SPRITE_SRC * zoom)

    def _vn3_compute_layout():
        slots = store.vn3_stage_slots
        order = _vn3_order()
        present = [t for t in order if t in slots]
        vw = float(renpy.config.screen_width)
        margin = float(fw_margin_x())
        avail = vw - 2.0 * margin
        _fv_canvas = (store._fv_manifest or {}).get("canvas", {})
        gap = float(_fv_canvas.get("gap_px", getattr(store, "WORK_SPRITE_GAP_PX", 28) or 28) or 28)
        sizes = {t: _vn3_natural_size(t) for t in present}
        nat_w = sum(w for w, _ in sizes.values())
        n = len(present)
        group_avail = avail - gap * max(0, n - 1)
        scale = 1.0
        if nat_w > 0 and group_avail < nat_w:
            scale = group_avail / nat_w
        store._vn3_group_scale = scale
        layout = {}
        if n == 0:
            store._vn3_stage_layout = layout
            return
        scaled_w = {t: sizes[t][0] * scale for t in present}
        total_w = sum(scaled_w.values()) + gap * (n - 1)
        cursor = (vw - total_w) / 2.0
        for t in present:
            w = scaled_w[t]
            layout[t] = cursor + w / 2.0
            cursor += w + gap
        store._vn3_stage_layout = layout

    def _vn3_compute_facing():
        """按席位横向位置自动判定朝向，写入每个 slot 的 flip。
        规则（auto，默认）：
          · 单人独白：保持源图基线朝向，不翻转；
          · 双人对峙：最左面向右（翻转），最右面向左（不翻）；
          · 三人及以上：最左面向右（翻转），最右面向左（不翻），居中向前（不翻）。
        显式 vn3_face(tag, "left"/"right") 覆盖自动结果。"""
        slots = store.vn3_stage_slots
        layout = getattr(store, "_vn3_stage_layout", {}) or {}
        present = sorted(slots.keys(), key=lambda t: layout.get(t, 0))
        for t in slots:
            slots[t]["flip"] = False
        if len(present) >= 2:
            slots[present[0]]["flip"] = True
            slots[present[-1]]["flip"] = False
        for t in slots:
            face = slots[t].get("face", "auto")
            if face == "left":
                slots[t]["flip"] = False
            elif face == "right":
                slots[t]["flip"] = True

    def vn3_face(tag, direction="auto"):
        """显式朝向接口：direction ∈ auto / left / right。"""
        tag = vn3_normalize_tag(tag)
        if not tag or tag not in store.vn3_stage_slots:
            return
        if direction not in ("auto", "left", "right"):
            direction = "auto"
        store.vn3_stage_slots[tag]["face"] = direction
        _vn3_compute_facing()
        _vn3_rebuild(store.vn3_speaker)

    def vn3_look_left(tag):
        vn3_face(tag, "left")

    def vn3_look_right(tag):
        vn3_face(tag, "right")

    def vn3_face_reset(tag):
        vn3_face(tag, "auto")

    def vn3_revert_transient():
        """把台上仍处于瞬态表情（默认仅 surprised）的角色回落为基准表情，
        同时清掉显式朝向覆盖与未消费的弹动叠加。新一句台词开场由 say 回调统一调用，
        避免震惊脸卡到下一镜。"""
        slots = store.vn3_stage_slots
        changed = False
        for t, s in slots.items():
            if s.get("expr") in VN3_TRANSIENT_EXPRS:
                s["expr"] = VN3_REST_EXPR
                store.vn3_stage_expr[t] = VN3_REST_EXPR
                changed = True
            if s.get("face") and s.get("face") != "auto":
                s["face"] = "auto"
                changed = True
            if s.get("bounce"):
                s["bounce"] = None
                changed = True
        if changed:
            _vn3_compute_layout()
            _vn3_compute_facing()
            _vn3_rebuild(store.vn3_speaker)

    def vn3_bounce(tag, kind="shock"):
        """显式触发一次强调弹动（kind: shock 震惊 / emphasis 其它强调情绪）。
        不改变表情，只在既有变换链上追加一次性一击回弹变换并重挂；供剧本 / QA 复用。
        减少动画开关或 QA 静态取证模式下回落恒等，不挂弹动。"""
        tag = vn3_normalize_tag(tag)
        if not tag or tag not in store.vn3_stage_slots:
            return
        reduce = False
        try:
            reduce = bool(fv_effect_reduce())
        except Exception:
            reduce = False
        static = getattr(store, "_fv_qa_static", False)
        store.vn3_stage_slots[tag]["bounce"] = kind
        z = VN3_SLOT_Z.get(store.vn3_stage_slots[tag].get("slot", "center"), 1)
        at = _vn3_at(tag, tag == store.vn3_speaker)
        if not (reduce or static):
            eff = fv_emphasis_bounce if kind == "emphasis" else fv_shock_bounce
            at = at + [eff]
        renpy.show(_vn3_image_name(tag), at_list=at, zorder=z)

    def _vn3_at(tag, focus):
        slots = store.vn3_stage_slots
        s = slots.get(tag) or {}
        scale = getattr(store, "_vn3_group_scale", 1.0) or 1.0
        th = vn3_target_h(tag) * scale
        layout = getattr(store, "_vn3_stage_layout", {}) or {}
        sh = int(renpy.config.screen_height)
        xc = int(round(layout.get(tag, renpy.config.screen_width / 2.0)))

        # QA / 弹动叠加量：_fv_qa_zoom 额外缩放，_fv_qa_yoff 额外纵向位移（px）。
        # 烘焙进既有裁切 / 定位链，复用其中心 / 底锚点；不另挂独立 Transform。
        extra_zoom = float(getattr(store, "_fv_qa_zoom", 1.0) or 1.0)
        extra_yoff = float(getattr(store, "_fv_qa_yoff", 0.0) or 0.0)

        norm = VN3_SPRITE_NORM.get(tag)
        if norm:
            bx, by, bw, bh = norm
            zoom = th / float(bh)
            dw = int(round(bw * zoom * extra_zoom))
            dh = int(round(bh * zoom * extra_zoom))
            crop_t = Transform(crop=(bx, by, bw, bh), xysize=(dw, dh))
        else:
            crop_t = Transform(zoom=th / float(VN3_SPRITE_SRC) * extra_zoom)

        pos_t = Transform(xpos=xc, ypos=int(sh), xanchor=0.5, yanchor=1.0,
                          yoffset=-26 + extra_yoff)
        color_t = vn3_char_focus if focus else vn3_char_dim

        # 朝向翻转：flip=True 时水平镜像（源图基线朝左，翻后朝右）。
        # 锚点固定水平中心，避免 xzoom=-1 绕左边缘镜像把立绘甩出场外。
        flip_t = Transform(xzoom=-1.0 if s.get("flip", False) else 1.0, xanchor=0.5)

        # 震惊弹动：surprised 表情挂一次性一击回弹变换；显式 bounce 状态可复用。
        _reduce = False
        try:
            _reduce = bool(fv_effect_reduce())
        except Exception:
            _reduce = False
        _static = getattr(store, "_fv_qa_static", False)
        eff_t = None
        if not (_reduce or _static):
            if s.get("expr") == "surprised":
                eff_t = fv_shock_bounce
            elif s.get("bounce") == "emphasis":
                eff_t = fv_emphasis_bounce
            elif s.get("bounce") == "shock":
                eff_t = fv_shock_bounce

        at = [crop_t, pos_t, flip_t, color_t]
        if eff_t is not None:
            at.insert(2, eff_t)
        return at

    def _vn3_image_name(tag):
        expr = store.vn3_stage_slots.get(tag, {}).get("expr") or VN3_DEFAULT_EXPR.get(tag, "neutral")
        return "%s %s" % (tag, expr)

    def _vn3_rebuild(focus_tag=None):
        """重排后把在场每个角色都按新席位 / 表情重建一遍；只 show 新人会导致旧人留旧席。
        独白（单人在场）且未指定焦点时，默认把在场角色作为焦点，避免单人全程压暗。"""
        slots = store.vn3_stage_slots
        _vn3_compute_facing()
        if focus_tag is None and len(slots) == 1:
            focus_tag = next(iter(slots))
        for t in list(slots.keys()):
            z = VN3_SLOT_Z.get(slots[t].get("slot", "center"), 1)
            renpy.show(_vn3_image_name(t), at_list=_vn3_at(t, t == focus_tag), zorder=z)

    def vn3_show(tag, expr="neutral", slot=None):
        tag = vn3_normalize_tag(tag)
        if not tag:
            return
        expr = vn3_expr_normalize(expr)
        store.vn3_stage_slots.setdefault(tag, {"expr": expr, "slot": "center", "face": "auto"})
        store.vn3_stage_slots[tag]["expr"] = expr
        store.vn3_stage_expr[tag] = expr
        vn3_relayout()
        _vn3_compute_layout()
        _vn3_compute_facing()
        _vn3_rebuild(tag)

    def vn3_focus(tag, expr=None):
        raw = tag
        tag = vn3_normalize_tag(tag)
        if not tag:
            return
        if expr is None:
            expr = VN3_DEFAULT_EXPR.get(tag, "neutral")
        expr = vn3_expr_normalize(expr)
        if tag not in store.vn3_stage_slots:
            vn3_show(tag, expr)
            return
        store.vn3_stage_expr[tag] = expr
        store.vn3_stage_slots[tag]["expr"] = expr
        prev = store.vn3_speaker
        store.vn3_speaker = tag
        hop = (prev != tag)
        vn3_relayout()
        _vn3_compute_layout()
        _vn3_compute_facing()
        for t in list(store.vn3_stage_slots.keys()):
            e = store.vn3_stage_expr.get(t, "neutral")
            vn3_hide_family(t)
            if t == tag:
                lst = _vn3_at(t, True) + ([vn3_speaker_hop] if hop else [])
            else:
                lst = _vn3_at(t, False)
            renpy.show("%s %s" % (t, e), at_list=lst, zorder=VN3_SLOT_Z.get(store.vn3_stage_slots[t].get("slot", "center"), 1))

    def vn3_hide(tag):
        tag = vn3_normalize_tag(tag)
        if not tag:
            return
        store.vn3_stage_slots.pop(tag, None)
        store.vn3_stage_expr.pop(tag, None)
        vn3_hide_family(tag)
        vn3_relayout()
        _vn3_compute_layout()
        _vn3_rebuild(store.vn3_speaker)

    def vn3_stage_reset():
        for tag in list(store.vn3_stage_slots.keys()):
            vn3_hide_family(tag)
        store.vn3_stage_slots = {}
        # 表情字典为对话框头像卡元数据：清台只撤舞台立绘，保留最近表情（D23）。
        store.vn3_speaker = None
        store._vn3_stage_layout = {}
        store._vn3_group_scale = 1.0

    def vn3_set_expr(tag, expr):
        tag = vn3_normalize_tag(tag)
        if tag in store.vn3_stage_slots:
            expr = vn3_expr_normalize(expr)
            store.vn3_stage_slots[tag]["expr"] = expr
            store.vn3_stage_expr[tag] = expr
            _vn3_compute_layout()
            _vn3_compute_facing()
            _vn3_rebuild(store.vn3_speaker)

    def vn3_stage_tags():
        return list(store.vn3_stage_slots.keys())

    def vn3_stage_metrics():
        """QA 口径：在场角色实测可见高 px、席位中心 x、左右轮廓与相邻间隙。"""
        slots = store.vn3_stage_slots
        order = _vn3_order()
        present = [t for t in order if t in slots]
        layout = getattr(store, "_vn3_stage_layout", {}) or {}
        scale = getattr(store, "_vn3_group_scale", 1.0) or 1.0
        _fv_canvas = (store._fv_manifest or {}).get("canvas", {})
        gap = float(_fv_canvas.get("gap_px", getattr(store, "WORK_SPRITE_GAP_PX", 28) or 28) or 28)
        out = {}
        prev_right = None
        for t in present:
            th = vn3_target_h(t) * scale
            norm = VN3_SPRITE_NORM.get(t)
            if norm:
                bx, by, bw, bh = norm
                zoom = th / float(bh)
                w = bw * zoom
            else:
                zoom = th / float(VN3_SPRITE_SRC)
                w = th
            xc = layout.get(t, renpy.config.screen_width / 2.0)
            left = xc - w / 2.0
            right = xc + w / 2.0
            gap_px = None if prev_right is None else round(left - prev_right, 1)
            out[t] = {
                "visible_h": round(th, 1),
                "zoom": round(zoom, 4),
                "center_x": round(xc, 1),
                "left": round(left, 1),
                "right": round(right, 1),
                "gap_px": gap_px,
                "group_scale": round(scale, 4),
            }
            prev_right = right
        return out

    def _vn3_scene_cast_reset(layer):
        if layer in (None, "master"):
            vn3_stage_reset()

    if _vn3_scene_cast_reset not in config.scene_callbacks:
        config.scene_callbacks.append(_vn3_scene_cast_reset)

    def vn3_say_face_callback(event, interact=True, **kwargs):
        if event != "show":
            return
        who = kwargs.get("who")
        if not who:
            return
        tag = VN3_NAME_TO_TAG.get(who) or vn3_normalize_tag(who)
        if not tag:
            return
        # 新一句台词开场：先把上一句残留的瞬态表情（震惊等）回落基准表情。
        vn3_revert_transient()
        store.vn3_speaker = tag
        store.vn3_stage_slots.setdefault(tag, {"expr": "neutral", "slot": "center", "face": "auto"})
        if store.vn3_stage_slots[tag].get("expr") is None:
            store.vn3_stage_slots[tag]["expr"] = "neutral"
        store.vn3_stage_expr[tag] = store.vn3_stage_slots[tag]["expr"]
        vn3_relayout()
        _vn3_compute_layout()
        _vn3_compute_facing()
        _vn3_rebuild(tag)

    def vn3_voice_guard_callback(event, interact=True, **kwargs):
        if event != "show":
            return
        who = kwargs.get("who")
        if who is None:
            try:
                pf = renpy.audio.music.get_playing(channel="voice")
                if pf is not None:
                    renpy.audio.music.stop("voice")
            except Exception:
                pass

    if vn3_say_face_callback not in config.all_character_callbacks:
        config.all_character_callbacks.append(vn3_say_face_callback)
    if vn3_voice_guard_callback not in config.all_character_callbacks:
        config.all_character_callbacks.append(vn3_voice_guard_callback)

    def vn3_set_speaker(char_id):
        store.vn3_speaker = vn3_normalize_tag(char_id)
        renpy.restart_interaction()

    # ============ fv_* 引擎别名（QA / 跨代际复用，与 vn3_* 实现同体）============

    def fv_show(tag, expr="neutral", focus="center"):
        vn3_show(tag, expr, focus)

    def fv_clear_stage():
        vn3_stage_reset()

    def fv_focus(tag, expr="neutral"):
        vn3_focus(tag, expr)
        store.vn3_speaker = vn3_normalize_tag(tag)

    def fv_set_expr(tag, expr):
        vn3_set_expr(tag, expr)

    def fv_revert_transient():
        vn3_revert_transient()

    def fv_bounce(tag, kind="shock"):
        vn3_bounce(tag, kind)

    def fv_look_left(tag):
        vn3_look_left(tag)

    def fv_look_right(tag):
        vn3_look_right(tag)

    def fv_face(tag, direction="auto"):
        vn3_face(tag, direction)

    def fv_stage_order():
        return list(store.vn3_stage_slots.keys())

    def fv_stage_tags():
        return vn3_stage_tags()

    def fv_stage_metrics():
        return vn3_stage_metrics()
