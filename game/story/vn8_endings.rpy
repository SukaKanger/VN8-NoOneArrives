# ============================================================================
# VN8《无人到站》七结局分流（Ch28 收束）
# 条件变量由前序章节累计；本文件提供判定分发 label 与七条结局分支。
# 与改稿目录 07_七结局_分流表.csv 一一对应；互斥，先命中先落定。
# ============================================================================

default vn8_evidence_count = 0      # 收齐的证据件数，阈值 6
default vn8_tear_count = 0          # 撕票计数，>0 触发撕票回程
default vn8_substitute = False       # 持候补票替下（E3 线）
default vn8_remain_guard = False    # 留下随车值守（E4 线）
default vn8_reporter_publish = True # 记者是否发稿（E6 线取 False）
default vn8_platform_received = False # 站台是否有人接（E2 线）
default vn8_chosen_ending = ""       # 落定结局号，供画廊/回访读取


# 判定分发：判定前提示先向玩家明示分叉条件，再按优先级互斥落定
label vn8_ending_dispatch:
    "票根袋在肘侧压着，袋底七张纸角硌着布面。走哪一条，取决于今夜收了几件证据、撕过几张票、稿子发不发。"
    "证据收齐六样、票一张没撕、稿子照发，车继续空驶，账有人记；证据不足、站台有人来接，人可以肉身离站；持候补票替下，自己脱离，把票主留在车上；选择留下，随车空驶，不再补票验票；撕过票，持票人作废，表里多出一条回程线；稿子不发，真相留在车上，和车一起被抹出时间表；哪条都不沾，人留车上，无站可下，无账可记。"

    if vn8_tear_count > 0:
        jump vn8_ending_e5
    elif vn8_substitute:
        jump vn8_ending_e3
    elif vn8_remain_guard:
        jump vn8_ending_e4
    elif not vn8_reporter_publish:
        jump vn8_ending_e6
    elif vn8_evidence_count >= 6 and vn8_tear_count == 0 and vn8_reporter_publish:
        jump vn8_ending_e1
    elif vn8_evidence_count < 6 and vn8_platform_received:
        jump vn8_ending_e2
    else:
        jump vn8_ending_e7


# —— E1 终点·登车 —— 情绪落点：克制的承担
label vn8_ending_e1:
    $ vn8_chosen_ending = "E1"
    $ vn3_bgm("ending_true", fade=2.0)
    # CG: CG28《天亮站台》：晨光铺进站台，两人并肩站在站钟下
    call vn8_cg_mount_ch28
    "证据六样收齐，票一张没撕，稿子照发出去。"
    "得到：车继续空驶，今夜的账有人记，1985 年那一班的名字不再被表吃掉。"
    "代价：祁志远放弃回到自己年代的机会，随车留任；历史原状不改写，他不被补进任何一份当代名单。"
    "空车在晨雾里拐过道岔，提灯挂回票房木钩，等下一班。"
    "那一班的名字留在账上，灯亮着，下一趟进站时有人照表叫号。"
    python:
        import os
        if os.environ.get("WIRE_QA") == "1":
            _d = os.environ.get("CLONE_QA_DIR", "qa_loopfix")
            os.makedirs(_d, exist_ok=True)
            renpy.screenshot(os.path.join(_d, "e1.png"))
            renpy.quit()
    return


# —— E2 真站·下车 —— 情绪落点：脱身的失重
label vn8_ending_e2:
    $ vn8_chosen_ending = "E2"
    # CG_PENDING：结局图 vn8_end_e2（外包新增：上官知行单人，站台栅门外湿石板路）。
    # 占位口径：交付前不 show 未定义图，保持背景 + 立绘；不顶替、不借帧（cg18 为祁/上官双人离别构图，禁用）。
    # 外包交付后解注下行，CG 挂点 zorder 100（与正文 CG 层一致，避免立绘压在 CG 上）：
    # show cg vn8_end_e2 zorder 100
    scene bg vn8_qing_tang_zhan_chu_kou_deng_xiang_wei with Dissolve(0.4)
    $ vn3_focus("shangguanzhixing", "neutral")
    "证据不足六样，站台那头有人来接。"
    "得到：上官知行肉身离站，走出栅门，石板路的湿印留在身后。"
    "代价：他有证可查的身份被留在车上，车上那一夜的座号、票根与见证栏不再随他入档。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg29 at cg_push_slow zorder 100
    "身后栅门落锁的响隔着雨传过来，他没回头，湿石板一路铺到站外。"
    python:
        import os
        if os.environ.get("WIRE_QA") == "1":
            _d = os.environ.get("CLONE_QA_DIR", "qa_loopfix")
            os.makedirs(_d, exist_ok=True)
            renpy.screenshot(os.path.join(_d, "e2.png"))
            renpy.quit()
    return


# —— E3 替票下车 —— 情绪落点：代偿的亏欠
label vn8_ending_e3:
    $ vn8_chosen_ending = "E3"
    # CG_PENDING：结局图 vn8_end_e3（外包新增：上官知行 + 候补者背影，邵正平不出现正脸）。
    # 占位口径：交付前不 show 未定义图，保持背景 + 立绘；不顶替、不借帧（cg12/cg24 为邵/上官构图，禁用）。
    # 外包交付后解注下行，CG 挂点 zorder 100（与正文 CG 层一致，避免立绘压在 CG 上）：
    # show cg vn8_end_e3 zorder 100
    scene bg vn8_wu_deng_zhan_che_men_bian_kuang_wang_fan with Dissolve(0.4)
    $ vn3_focus("shangguanzhixing", "serious")
    "候补票前置成立，持票人由候补者替下。"
    "得到：自己脱离列车，人走下站台。"
    "代价：被替下的原持票人把票主留在车上，候补者从此与那张票再无账可对。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg30 at cg_push_slow zorder 100
    "车门在身后合拢，他手里那张候补票折了角，原车那个座，再没人来认。"
    python:
        import os
        if os.environ.get("WIRE_QA") == "1":
            _d = os.environ.get("CLONE_QA_DIR", "qa_loopfix")
            os.makedirs(_d, exist_ok=True)
            renpy.screenshot(os.path.join(_d, "e3.png"))
            renpy.quit()
    return


# —— E4 空车留守 —— 情绪落点：值守的孤坐
label vn8_ending_e4:
    $ vn8_chosen_ending = "E4"
    scene bg vn8_wei_sheng_suo_zhi_ban_zhuo with Dissolve(0.4)
    $ vn3_focus("qizhiyuan", "sad")
    # CG_PENDING：结局图 vn8_end_e4（外包新增：祁志远单人，车长室孤坐）。
    # 占位口径：交付前不 show 未定义图，保持背景 + 立绘；不顶替、不借帧。
    # cg26 条件复用复核不过：站姿持麦动作与「孤坐」不符，麦克风为前景焦点不可裁切遮挡，维持 blocked，不复用、不借帧。
    # 外包交付后解注下行，CG 挂点 zorder 100（与正文 CG 层一致，避免立绘压在 CG 上）：
    # show cg vn8_end_e4 zorder 100
    "乘客全下车，选择留下随车。"
    "得到：不再补票，不再验票，车长室的位子永远留给他。"
    "代价：他失去与乘客同站下车的机会，下一班、再下一班都与他无关。"
    "车长室的灯从天黑亮到天亮，窗外站牌一块一块退过去，没有一块为他停。"
    python:
        import os
        if os.environ.get("WIRE_QA") == "1":
            _d = os.environ.get("CLONE_QA_DIR", "qa_loopfix")
            os.makedirs(_d, exist_ok=True)
            renpy.screenshot(os.path.join(_d, "e4.png"))
            renpy.quit()
    return


# —— E5 撕票回程 —— 情绪落点：撕票的反噬
label vn8_ending_e5:
    $ vn8_chosen_ending = "E5"
    $ vn3_bgm("ending_bad", fade=2.0)
    scene bg vn8_wu_deng_zhan_gui_dao_dao_zha with Dissolve(0.4)
    $ vn3_focus("shangguanzhixing", "serious")
    # CG_PENDING：结局图 vn8_end_e5（外包新增：上官知行单人，站台边轨道）。
    # 占位口径：交付前不 show 未定义图，保持背景 + 立绘；blocked 件不可用，不借帧。
    # 外包交付后解注下行，CG 挂点 zorder 100（与正文 CG 层一致，避免立绘压在 CG 上）：
    # show cg vn8_end_e5 zorder 100
    "今夜撕过票，持票记录作废。"
    "得到：表里多出一条回程线，票根的回声还能摸到轨道。"
    "代价：持票人作废，永远挂在 1985-04-07，不再被任何当代车次收录。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg31 at cg_push_slow zorder 100
    "回程线在图上弯到一半就断了，轨道还在走，票根上的名字再没被念出来。"
    python:
        import os
        if os.environ.get("WIRE_QA") == "1":
            _d = os.environ.get("CLONE_QA_DIR", "qa_loopfix")
            os.makedirs(_d, exist_ok=True)
            renpy.screenshot(os.path.join(_d, "e5.png"))
            renpy.quit()
    return


# —— E6 沉默·同乘 —— 情绪落点：封存的共乘
label vn8_ending_e6:
    $ vn8_chosen_ending = "E6"
    scene bg vn8_kong_che_xian_che_xiang_kong_zuo_pai with Dissolve(0.4)
    $ vn3_focus("shangguanzhixing", "neutral")
    $ vn3_focus("qizhiyuan", "neutral")
    # CG_PENDING：结局图 vn8_end_e6（外包新增：上官知行 + 祁志远，空车厢封存共乘）。
    # 占位口径：交付前不 show 未定义图，保持背景 + 立绘；不顶替、不借帧（cg22 为门口双人构图，禁用）。
    # 外包交付后解注下行，CG 挂点 zorder 100（与正文 CG 层一致，避免立绘压在 CG 上）：
    # show cg vn8_end_e6 zorder 100
    "稿子压下，不对外发。"
    "得到：他和车一起留下，台账与随身物留在原位，不被外界翻检。"
    "代价：真相留在车上无人见证，车与这一夜一起被抹出时间表。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg32 at cg_push_slow zorder 100
    "台账的灰落回封面，车空着驶出区段，表上这一夜的格子，谁也没补上。"
    python:
        import os
        if os.environ.get("WIRE_QA") == "1":
            _d = os.environ.get("CLONE_QA_DIR", "qa_loopfix")
            os.makedirs(_d, exist_ok=True)
            renpy.screenshot(os.path.join(_d, "e6.png"))
            renpy.quit()
    return


# —— E7 兜底无站 —— 情绪落点：悬置的留白
label vn8_ending_e7:
    $ vn8_chosen_ending = "E7"
    $ vn3_bgm("ending_hidden", fade=2.0)
    scene bg vn8_che_xiang_lian_jie_chu_can_che_che_xiang with Dissolve(0.4)
    $ vn3_focus("shangguanzhixing", "neutral")
    # CG_PENDING：结局图 vn8_end_e7（外包新增：上官知行单人，无名区段车厢连接处）。
    # 占位口径：交付前不 show 未定义图，保持背景 + 立绘；不顶替、不借帧（cg18 为双人雾站，禁用）。
    # 外包交付后解注下行，CG 挂点 zorder 100（与正文 CG 层一致，避免立绘压在 CG 上）：
    # show cg vn8_end_e7 zorder 100
    "证据、候补、留守、发稿，哪一条都没有落定。"
    "代价：人留车上，无站可下，无账可记；表上没有给他留格子。"
    "得到：没有新的身份，也没有拿到站口，只留在这一段无名区段。"
    "悬置的留白。"
    # 结局收束 CG · D 集新增槽位 2026-12-07（仅挂点，不增删台词与分支）
    show cg33 at cg_push_slow zorder 100
    "连接处的风从两节车厢之间穿过去，下一张票根印出来，座号那一栏是空的。"
    python:
        import os
        if os.environ.get("WIRE_QA") == "1":
            _d = os.environ.get("CLONE_QA_DIR", "qa_loopfix")
            os.makedirs(_d, exist_ok=True)
            renpy.screenshot(os.path.join(_d, "e7.png"))
            renpy.quit()
    return
