# ============================================================================
#  无人到站 · 作品配置（本工程唯一允许手写的文件）
#  禁止在此改样式 / 点位 / 字号 / 圆角 / 间距；只允许下列参数。
#  口径基准：VN4《洛瑟兰王庭》已验收样板；身高 185cm ↔ 基准可见高 832px。
# ============================================================================

define WORK_ID = "vn8"
define WORK_SLUG = "empty_terminus"
define WORK_TITLE_ZH = "无人到站"
define WORK_TITLE_EN = "NoOneArrives"
define WORK_BUILD_NAME = "NoOneArrives"
define WORK_PACKAGE = "com.sukakanger.empty_terminus"
define WORK_PUBLISHER = "SukaKanger Produced。"

# ---- 版本号档位（单一真值在 core/50_ui_version.rpy 拼合，此处只覆盖档位）----
define WORK_VERSION_MAJOR = 1
define WORK_VERSION_YEAR = 2026
define WORK_VERSION_CHAPTERS = 28
define WORK_VERSION_PATCH = 2
define WORK_VERSION_STAGE = "5-beta"
define WORK_PLATFORM = "win"

# ---- P0 开局三门槛差异绑定 ----
# 现有取名屏名（回灌通用取名组件到位后切换为新组件屏名）。
define WORK_NAME_SCREEN = "vn3_name_entry"
# 开局设置页底部主按钮文案（按本部空站台气质定制，七部不重复）。
define WORK_START_BUTTON = "检票，登上末班车"

# ---- 主菜单 Logo（字形 alpha 包围盒居中；顶边安全距 / 限高走本层配置）----
define WORK_LOGO_MASK = "images/branding/logo_hq_vn8.png"
define WORK_LOGO_SRC = "images/branding/logo_hq_vn8.png"
define WORK_LOGO_W = 762
define WORK_LOGO_H = 270
define WORK_LOGO_BBOX = (345, 258, 1400, 641)
define WORK_LOGO_CENTER_X = 0.5
define WORK_LOGO_TOP_MARGIN = 56
define WORK_LOGO_MAX_H = 200

# ---- 主题令牌（唯一主题入口；界面模块只引用 FV_* 令牌名，不写死色值）----
define WORK_PALETTE = {
        "FV_GOLD": "#c9a45c",
        "FV_GOLD_SOFT": "#D5B880",
        "FV_GOLD_DIM": "#8D7340",
        "FV_INK": "#dde7ee",
        "FV_DIM": "#8295a5",
        "FV_FAINT": "#54616B",
        "FV_PANEL": "#111c26",
        "FV_PANEL_HI": "#172531",
        "FV_PAPER": "#d8cbb2",
        "FV_PAPER_HI": "#DDD1BB",
        "FV_PAPER_INK": "#1b232b",
}

# ---- 背景钩子 ----
define WORK_BG_DAY = "images/bg/VN8-001.jpg"
define WORK_BG_NIGHT = "images/bg/VN8-001.jpg"
define WORK_BG_MENU_NIGHT = "images/bg/VN8-001.jpg"
define WORK_BG_LOADING = "images/bg/VN8-002.jpg"
# 本地外壳兼容键名（沿用工程内既有读取点）
define WORK_MENU_BG_FILE = "images/bg/VN8-001.jpg"
define WORK_LOADING_BG_FILE = "images/bg/VN8-002.jpg"
define WORK_DAY_BG_FILE = "images/bg/VN8-001.jpg"
# 主菜单背景分流：gradient = 共享层分层渐变（顶/底色取本部令牌）；image = 整张主菜单图。
define WORK_MENU_BG_MODE = "auto"

# ---- 主角 / 称呼 ----
define WORK_PROTAG_TAG = "chenglicheng"
define WORK_NAME_TO_TAG = {
        "程立诚": "chenglicheng",
        "祁志远": "qizhiyuan",
        "上官知行": "shangguanzhixing",
        "邵正平": "shaozhengping",
        "温景川": "wenjingchuan",
        "闻绍庭": "wenshaoting",
        "叶朗": "yelang",
        "岳鹏": "yuepeng",
        "广播": "announce",
}
define WORK_BUST_CROP = {
    "chenglicheng": (441, 58, 380, 380),
    "qizhiyuan": (590, 50, 471, 471),
    "shangguanzhixing": (918, 59, 380, 380),
    "shaozhengping": (512, 39, 601, 601),
    "wenjingchuan": (581, 58, 380, 380),
    "wenshaoting": (521, 51, 455, 455),
    "yelang": (518, 58, 380, 380),
    "yuepeng": (500, 35, 620, 620),
}
define WORK_DEFAULT_PLAYER = "程立诚"
define WORK_NAME_PREFIX = ""
define WORK_PLAYER_SURNAME = "程"
define WORK_PLAYER_ALIASES = {"honorific": ['程大人'], "diminutive": ['小程'], "title": ['旅客']}
define WORK_TYPE_SOUND_ENABLED = False
# 逐字打字音绑定（素材全部取自本部既有 audio/ui，不新生成）；留空列表 = 静音。
define WORK_TYPE_TICKS = ["audio/ui/type_2.wav"]
define WORK_TYPE_TICK_VOLUME = 0.22

# ---- 发行外链（占位聚合兜底；建独立页后只改本层）----
define WORK_ITCH_URL = "https://vlink.cc/sukakanger"
define WORK_URL_VLINK = "https://vlink.cc/sukakanger"
define WORK_URL_BILI = "https://space.bilibili.com/"
define WORK_URL_AFDIAN = "https://afdian.com/a/sukakanger"
define WORK_URL_GITHUB = "https://github.com/SukaKanger"
define WORK_URL_DOUYIN = "https://www.douyin.com/"
define WORK_URL_YUEDONG = ""

# ---- 章节 / CG / 结局计数（init -50 赋值，晚于 work 配置加载）----
init -50 python:
    store.WORK_VERSION_MAJOR    = 1
    store.WORK_VERSION_YEAR     = 2026
    store.WORK_VERSION_CHAPTERS = 28
    store.WORK_VERSION_PATCH     = 2
    store.WORK_VERSION_STAGE    = "5-beta"
    store.WORK_CHAPTER_TOTAL = 28
    store.WORK_CG_TOTAL = 33
    store.WORK_ENDING_TOTAL = 7

# ---- 舞台归一化与身高分档（离线实测包围盒；框架层不内置角色表）----
init python:

    # 基准：185cm ↔ WORK_SPRITE_H；各角色可见高 = 768 × cm / 185（旧 832 留档）。
    WORK_SPRITE_H = 768  # 旧值 832（832 口径留档，20261201 切 768 着色像素基准）
    WORK_SPRITE_REF_CM = 185
    WORK_SPRITE_GAP_PX = 28

    WORK_SPRITE_NORM = {
        "qizhiyuan": (408, 93, 721, 1428),
        "shangguanzhixing": (133, 93, 1275, 1428),
        "wenjingchuan": (517, 91, 503, 1430),
        "chenglicheng": (325, 91, 885, 1430),
        "shaozhengping": (0, 94, 1536, 1426),
        "yuepeng": (403, 91, 730, 1429),
        "wenshaoting": (490, 92, 557, 1429),
        "yelang": (545, 92, 446, 1428),
    }

    WORK_SPRITE_HEIGHT_CM = {
        "qizhiyuan": 185,
        "shangguanzhixing": 178,
        "wenjingchuan": 175,
        "chenglicheng": 168,
        "shaozhengping": 195,
        "yuepeng": 190,
        "wenshaoting": 185,
        "yelang": 180,
    }

    # CG 逐张焦点表：left/center/right；理由见备注。20:9 全画幅不变形。
    WORK_CG_FOCUS = {
        "cg01": ("center", "双人站台，构图左右对称"),
        "cg02": ("center", "双人车厢中段对立场面居中"),
        "cg03": ("center", "站者左、坐者右，双人平衡构图"),
        "cg04": ("center", "双人车厢座位对坐，主体居中"),
        "cg05": ("left", "两人倚左侧阀门，手部动作在左半，右半为暗墙"),
        "cg06": ("center", "两人俯案居中对查"),
        "cg07": ("center", "左右各一，车门两侧平衡"),
        "cg08": ("center", "桌前双人对坐居中"),
        "cg09": ("center", "车厢过道双人分列，中轴构图"),
        "cg10": ("center", "俯身者与医者居中"),
        "cg11": ("center", "车厢群像居中排布"),
        "cg12": ("center", "门侧双人，主体居中"),
        "cg13": ("center", "两人围电台居中"),
        "cg14": ("center", "医者主位居中，其后侍从偏右"),
        "cg15": ("center", "车头两人对控，中轴"),
        "cg16": ("center", "两人共看地图居中"),
        "cg17": ("center", "车厢排座群像，整体居中"),
        "cg18": ("left", "狼探身左侧车窗，动作主体在画面左缘"),
        "cg19": ("right", "两名乘客立于右半站台，光源偏右"),
        "cg20": ("center", "车门光口双人居中"),
        "cg21": ("center", "医者护理居中双人"),
        "cg22": ("center", "门口双人居中"),
        "cg23": ("center", "车厢排座群像居中"),
        "cg24": ("center", "案前双人书写居中"),
        "cg25": ("left", "两人在左侧昏暗过道，右半空座车廊"),
        "cg26": ("center", "控制台单人居中"),
        "cg27": ("center", "门口逆光双人居中"),
        "cg28": ("right", "两人走在右侧站台光带中"),
    }

define WORK_BG_MENU_DAY = "images/bg/VN8-165.jpg"
