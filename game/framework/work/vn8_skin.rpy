# ============================================================================
#  VN8 主题皮肤覆盖（作品级，晚于引擎模块加载）
#  把模块绑定的主题别名 / 通用样式重指向 vn8 部件；不改版式、点位、字号。
#  直接贴图路径的旧件已由 install_skin_vn8.py 落盘替换。
# ============================================================================

init offset = 3

# ---------- 面板 / 卡片别名 ----------
image vn3_slice_section = Frame("images/ui/vn8/panel.png", 20, 20, 20, 20)
image vn3_slice_paper = Frame("images/ui/vn8/panel_row.png", 16, 16, 16, 16)
image vn3_card_dark = Frame("images/ui/vn8/save_slot.png", 18, 18, 18, 18)
image vn3_card_dark_hover = Frame("images/ui/vn8/save_slot_hover.png", 18, 18, 18, 18)
image vn3_card_dark_select = Frame("images/ui/vn8/save_slot_hover.png", 18, 18, 18, 18)

# ---------- 画廊锁定槽·悬停态（锁定专用切片别名，待画廊样式接入） ----------
image vn3_card_dark_locked_hover = Frame("images/ui/vn8/gallery_card_locked_hover.png", 18, 18, 18, 18)

# ---------- 通用主按钮 ----------
style button:
    background Frame("images/ui/vn8/button_primary.png", 14, 14, 14, 14)
    hover_background Frame("images/ui/vn8/button_primary_hover.png", 14, 14, 14, 14)
    selected_background Frame("images/ui/vn8/button_primary_pressed.png", 14, 14, 14, 14)
    insensitive_background Frame("images/ui/vn8/button_primary_disabled.png", 14, 14, 14, 14)

# ---------- 选项按钮 ----------
style choice_button:
    background Frame("images/ui/vn8/choice.png", 16, 16, 16, 16)
    hover_background Frame("images/ui/vn8/choice_hover.png", 16, 16, 16, 16)

style vn3_choice_btn:
    background Frame("images/ui/vn8/choice.png", 16, 16, 16, 16)
    hover_background Frame("images/ui/vn8/choice_hover.png", 16, 16, 16, 16)
    selected_background Frame("images/ui/vn8/choice_selected.png", 16, 16, 16, 16)
    insensitive_background Frame("images/ui/vn8/choice_disabled.png", 16, 16, 16, 16)

style vn3_choice_btn_text:
    color VN3_INK
    hover_color VN3_PAPER_HI
    selected_color VN3_PAPER_HI

style vn3_btn:
    background Frame("images/ui/vn8/button_primary.png", 14, 14, 14, 14)
    hover_background Frame("images/ui/vn8/button_primary_hover.png", 14, 14, 14, 14)
    selected_background Frame("images/ui/vn8/button_primary_pressed.png", 14, 14, 14, 14)
    insensitive_background Frame("images/ui/vn8/button_primary_disabled.png", 14, 14, 14, 14)

style button_text:
    color VN3_INK
    hover_color VN3_PAPER_HI
    selected_color VN3_PAPER_HI

style vn3_btn_text:
    color VN3_INK
    hover_color VN3_PAPER_HI
    selected_color VN3_PAPER_HI

style vn3_hud_tool_text:
    color VN3_DIM
    hover_color VN3_GOLD_SOFT
    selected_color VN3_GOLD

# ---------- 主菜单条目：幽灵描边 ----------
style vn3_menu_button:
    background None
    hover_background Frame("images/ui/vn8/button_ghost_outline_hover.png", 12, 12, 12, 12)
    selected_background Frame("images/ui/vn8/button_ghost_outline_normal.png", 12, 12, 12, 12)
    insensitive_background None

# ---------- 游戏内导航条：行板 / 选中签 ----------
style vn3_nav_button:
    background Frame("images/ui/vn8/panel_row.png", 14, 14, 14, 14)
    hover_background Frame("images/ui/vn8/tab_active.png", 12, 12, 12, 12)
    selected_background Frame("images/ui/vn8/tab_active.png", 12, 12, 12, 12)
    insensitive_background None

# ---------- 滑条 ----------
style vn3_bar:
    left_bar Frame("images/ui/vn8/ui_aux/bar_fill.png", 6, 0)
    right_bar Frame("images/ui/vn8/ui_aux/bar_track.png", 6, 0)
    thumb Transform("images/ui/vn8/ui_aux/slider_thumb.png", zoom=0.55)

# ---------- 滚动条 ----------
style game_menu_vscrollbar:
    thumb Frame("images/ui/vn8/ui_aux/scroll_thumb.png", 4, 4)

style vscrollbar:
    thumb Frame("images/ui/vn8/ui_aux/scroll_thumb.png", 4, 4)
